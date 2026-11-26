from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import unicodedata

from melty_font import CP932_TO_PTBR_CHAR, PTBR_CHAR_TO_CP932


CP932 = "cp932"
BASIC_SAFE_PROFILE = "basic-safe"

WINDOW_MAX_WIDTHS = {
    0: 62,
    1: 50,
    2: 50,
}
DEFAULT_WINDOW_MAX_WIDTH = 50


PUNCTUATION_FALLBACKS = {
    "\u2013": "-",
    "\u2014": "-",
    "\u2015": "\u2500",
    "\u2026": "...",
    "\u2212": "-",
}


@dataclass(frozen=True)
class TextOverflow:
    relative_path: str
    block_index: int
    text: str
    widths: tuple[int, ...]


@dataclass(frozen=True)
class TemplateLineSpec:
    width: int
    indent: int
    suffix_backslash: bool


def strip_utf8_bom(text: str) -> str:
    if text.startswith("\ufeff"):
        return text[1:]
    return text


def split_script_lines(text: str) -> list[str]:
    lines = re.split(r"\r\n|\n|\r", text)
    if lines and lines[-1] == "":
        lines = lines[:-1]
    return lines


def is_command_line(line: str) -> bool:
    line = strip_utf8_bom(line)
    if line.startswith("//"):
        return True
    if re.match(r"^[A-Z]{2}(\s|$)", line):
        return True
    if line == "\\":
        return True
    if line == "\x1A":
        return True
    return False


def to_editable_text(text: str) -> str:
    out: list[str] = []
    for char in text:
        mapped_pt = CP932_TO_PTBR_CHAR.get(char)
        if mapped_pt is not None:
            out.append(mapped_pt)
            continue
        code = ord(char)
        if code == 0x3000:
            out.append(" ")
        elif 0xFF01 <= code <= 0xFF5E:
            out.append(chr(code - 0xFEE0))
        else:
            out.append(char)
    return "".join(out)


def _cp932_encodable(text: str) -> bool:
    try:
        text.encode(CP932)
        return True
    except UnicodeEncodeError:
        return False


def normalize_safe_characters(text: str) -> str:
    normalized = to_editable_text(text).replace("\r", "").replace("\n", "")
    out: list[str] = []
    for char in normalized:
        if char in PTBR_CHAR_TO_CP932:
            out.append(char)
            continue

        if _cp932_encodable(char):
            out.append(char)
            continue

        fallback = PUNCTUATION_FALLBACKS.get(char)
        if fallback is not None:
            out.append(fallback)
            continue

        decomposed = unicodedata.normalize("NFKD", char)
        stripped = "".join(piece for piece in decomposed if unicodedata.category(piece) != "Mn")
        if stripped and all(ord(piece) < 128 for piece in stripped):
            out.append(stripped)
            continue

        raise ValueError(f"Caractere nao suportado para build seguro: {repr(char)}")

    return "".join(out)


def encode_patch_text(text: str) -> str:
    out: list[str] = []
    open_quote = True
    for i, char in enumerate(text):
        mapped_cp932 = PTBR_CHAR_TO_CP932.get(char)
        if mapped_cp932 is not None:
            out.append(mapped_cp932)
            continue
        if char == '"':
            # ASCII '"' -> U+FF02 (CP932 0xEEFC) is missing in FONT.FNT;
            # map to native CP932 curly quotes “ (0x8167) / ” (0x8168).
            prev_ch = text[i - 1] if i > 0 else ""
            if open_quote or prev_ch in ("", " ", "(", "[", "-", "─", "―"):
                out.append("\u201c")
                open_quote = False
            else:
                out.append("\u201d")
                open_quote = True
            continue
        code = ord(char)
        if char == "\\":
            out.append(char)
        elif char == " ":
            out.append(chr(0x3000))
        elif 0x21 <= code <= 0x7E:
            out.append(chr(code + 0xFEE0))
        else:
            out.append(char)
    return "".join(out)


def _split_segments(lines: list[str]) -> list[tuple[bool, list[str]]]:
    segments: list[tuple[bool, list[str]]] = []
    current: list[str] = []
    current_is_text: bool | None = None

    for line in lines:
        if not line.strip():
            if current_is_text is None:
                current = [line]
                current_is_text = False
            else:
                current.append(line)
            continue

        line_is_text = not is_command_line(line)
        if current_is_text is None or line_is_text != current_is_text:
            if current:
                segments.append((current_is_text or False, current))
            current = [line]
            current_is_text = line_is_text
        else:
            current.append(line)

    if current:
        segments.append((current_is_text or False, current))
    return segments


def _leading_spaces(line: str) -> int:
    count = 0
    for char in line:
        if char == " ":
            count += 1
        else:
            break
    return count


def _line_without_suffix_backslash(line: str) -> tuple[str, bool]:
    if line != "\\" and line.endswith("\\"):
        return line[:-1], True
    return line, False


def _build_template_specs(
    lines: list[str],
    window_max_width: int | None = None,
) -> list[TemplateLineSpec]:
    specs: list[TemplateLineSpec] = []
    for line in lines:
        if not line.strip():
            continue
        clean_line, suffix_backslash = _line_without_suffix_backslash(line)
        editable_line = to_editable_text(clean_line)
        indent = _leading_spaces(editable_line)
        width = len(editable_line)
        if window_max_width is not None:
            width = max(width, window_max_width)
        specs.append(
            TemplateLineSpec(
                width=width,
                indent=indent,
                suffix_backslash=suffix_backslash,
            )
        )
    return specs


def _normalize_editable_block(lines: list[str]) -> str:
    cleaned_parts: list[str] = []
    for line in lines:
        if not line.strip():
            continue
        clean_line, _ = _line_without_suffix_backslash(line.rstrip())
        cleaned_parts.append(to_editable_text(clean_line).strip())
    return re.sub(r"\s+", " ", " ".join(cleaned_parts)).strip()


def _split_long_word(word: str, width: int) -> list[str]:
    if width <= 0:
        raise ValueError("Largura invalida para quebra de palavra")
    return [word[i : i + width] for i in range(0, len(word), width)] or [""]


def _wrap_block_to_specs(
    block_text: str,
    specs: list[TemplateLineSpec],
    auto_extend: bool = False,
) -> list[str]:
    if not specs:
        return []

    if not block_text:
        return [(" " * spec.indent).rstrip() for spec in specs]

    words = [word for word in block_text.split(" ") if word]
    wrapped: list[str] = []

    active_specs = list(specs)
    idx = 0
    while idx < len(active_specs):
        spec = active_specs[idx]
        available = max(1, spec.width - spec.indent)
        current = ""

        while words:
            word = words[0]
            if len(word) > available:
                pieces = _split_long_word(word, available)
                if current:
                    break
                current = pieces[0]
                words[0] = "".join(pieces[1:])
                if not words[0]:
                    words.pop(0)
                break

            candidate = word if not current else f"{current} {word}"
            if len(candidate) <= available:
                current = candidate
                words.pop(0)
            else:
                break

        wrapped.append((" " * spec.indent) + current)
        idx += 1

        # Auto-extend: if there are remaining words past the last spec,
        # add extra lines using the last spec's width.
        if words and idx >= len(active_specs):
            if auto_extend:
                active_specs.append(TemplateLineSpec(
                    width=specs[-1].width,
                    indent=specs[-1].indent,
                    suffix_backslash=specs[-1].suffix_backslash,
                ))
            else:
                raise OverflowError(f"Texto excedeu o template: {block_text}")

    return wrapped


def export_texts(extracted_dir: str | Path, editable_dir: str | Path) -> int:
    source_root = Path(extracted_dir)
    output_root = Path(editable_dir)
    output_root.mkdir(parents=True, exist_ok=True)

    count = 0
    for txt_path in sorted(source_root.rglob("*.TXT")):
        rel = txt_path.relative_to(source_root)
        destination = output_root / rel
        destination.parent.mkdir(parents=True, exist_ok=True)

        raw = txt_path.read_bytes().decode(CP932)
        lines = split_script_lines(raw)

        exported: list[str] = []
        for line in lines:
            if is_command_line(line):
                exported.append(line)
            else:
                exported.append(to_editable_text(line))

        destination.write_bytes(("\r\n".join(exported) + "\r\n").encode("utf-8"))
        count += 1

    return count


def compile_texts(
    stage_dir: str | Path,
    editable_dir: str | Path,
    profile: str = BASIC_SAFE_PROFILE,
    unsafe_passthrough: bool = False,
) -> tuple[int, list[TextOverflow]]:
    if profile != BASIC_SAFE_PROFILE:
        raise ValueError(f"Perfil de compilacao desconhecido: {profile}")

    stage_root = Path(stage_dir)
    editable_root = Path(editable_dir)
    overflows: list[TextOverflow] = []
    count = 0

    for editable_path in sorted(editable_root.rglob("*.TXT")):
        rel = editable_path.relative_to(editable_root)
        stage_path = stage_root / rel
        if not stage_path.is_file():
            raise FileNotFoundError(f"TXT editavel nao existe no template: {rel}")

        original_raw = stage_path.read_bytes().decode(CP932)
        editable_raw = editable_path.read_text(encoding="utf-8-sig")

        original_lines = split_script_lines(original_raw)
        editable_lines = split_script_lines(editable_raw)

        exported_original_lines = [
            line if is_command_line(line) else to_editable_text(line)
            for line in original_lines
        ]
        if editable_lines == exported_original_lines:
            count += 1
            continue

        original_segments = _split_segments(original_lines)
        editable_segments = _split_segments(editable_lines)

        original_text_segments = [segment for is_text, segment in original_segments if is_text]
        editable_text_segments = [segment for is_text, segment in editable_segments if is_text]
        if len(original_text_segments) != len(editable_text_segments):
            raise ValueError(
                f"Quantidade de blocos de texto divergiu em {rel}: "
                f"template={len(original_text_segments)} editavel={len(editable_text_segments)}"
            )

        rebuilt_lines: list[str] = []
        text_index = 0
        current_window = 0

        for is_text, segment_lines in original_segments:
            if not is_text:
                for cmd_line in segment_lines:
                    win_match = re.match(r"^(?:MD|MP)\s+(\d+)", cmd_line.strip())
                    if win_match:
                        current_window = int(win_match.group(1))
                rebuilt_lines.extend(segment_lines)
                continue

            editable_segment = editable_text_segments[text_index]
            text_index += 1

            original_editable_segment = [
                to_editable_text(line) if line.strip() else line
                for line in segment_lines
            ]
            if editable_segment == original_editable_segment:
                rebuilt_lines.extend(segment_lines)
                continue

            if unsafe_passthrough:
                rebuilt_segment: list[str] = []
                for editable_line in editable_segment:
                    if editable_line == "":
                        rebuilt_segment.append("")
                        continue
                    rebuilt_segment.append(
                        encode_patch_text(normalize_safe_characters(editable_line))
                    )
                rebuilt_lines.extend(rebuilt_segment)
                continue

            window_max_width = WINDOW_MAX_WIDTHS.get(current_window, DEFAULT_WINDOW_MAX_WIDTH)
            specs = _build_template_specs(segment_lines, window_max_width=window_max_width)
            editable_block = _normalize_editable_block(editable_segment)

            try:
                wrapped = _wrap_block_to_specs(editable_block, specs, auto_extend=True)
            except OverflowError:
                overflows.append(
                    TextOverflow(
                        relative_path=str(rel).replace("\\", "/"),
                        block_index=text_index,
                        text=editable_block,
                        widths=tuple(spec.width for spec in specs),
                    )
                )
                wrapped = [to_editable_text(_line_without_suffix_backslash(line)[0]) for line in segment_lines if line.strip()]

            # Build the full specs list (original + any auto-extended ones)
            extended_specs = list(specs)
            while len(extended_specs) < len(wrapped):
                extended_specs.append(TemplateLineSpec(
                    width=specs[-1].width,
                    indent=specs[-1].indent,
                    suffix_backslash=False,
                ))

            if len(extended_specs) > len(specs) and specs[-1].suffix_backslash:
                extended_specs[len(specs) - 1] = TemplateLineSpec(
                    width=specs[-1].width,
                    indent=specs[-1].indent,
                    suffix_backslash=False,
                )
                extended_specs[-1] = TemplateLineSpec(
                    width=extended_specs[-1].width,
                    indent=extended_specs[-1].indent,
                    suffix_backslash=True,
                )

            compiled_lines: list[str] = []
            for wrapped_line, spec in zip(wrapped, extended_specs):
                encoded_line = encode_patch_text(normalize_safe_characters(wrapped_line))
                if spec.suffix_backslash:
                    encoded_line += "\\"
                compiled_lines.append(encoded_line)

            compiled_iter = iter(compiled_lines)
            rebuilt_segment: list[str] = []
            for original_line in segment_lines:
                if original_line.strip():
                    rebuilt_segment.append(next(compiled_iter))
                else:
                    rebuilt_segment.append(original_line)
            # Append any extra lines from auto-extend
            for extra_line in compiled_iter:
                rebuilt_segment.append(extra_line)
            rebuilt_lines.extend(rebuilt_segment)

        final_text = "\r\n".join(rebuilt_lines) + "\r\n"
        stage_path.write_bytes(final_text.encode(CP932))
        count += 1

    return count, overflows
