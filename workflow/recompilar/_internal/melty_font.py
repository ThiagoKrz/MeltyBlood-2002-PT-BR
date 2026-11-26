from __future__ import annotations

from pathlib import Path
import struct


CP932 = "cp932"
FONT_HEADER_SIZE = 8
FONT_TABLE_SIZE = 0xFDFE
FONT_BITMAP_OFFSET = FONT_HEADER_SIZE + FONT_TABLE_SIZE
FONT_SJIS_BASE = 0x8100
GLYPH_WIDTH = 8
GLYPH_HEIGHT = 16
GLYPH_BYTES = 64  # 8x16 @ 4bpp (2 pixels per byte, high nibble = left, low nibble = right)

# 28 PT-BR characters mapped to unused CP932 Cyrillic slots that already exist in FONT.FNT.
# Zero occurrences of Cyrillic in all 62 original Melty Blood .TXT scripts.
PTBR_CHAR_TO_CP932: dict[str, str] = {
    # Lowercase accented
    "á": "а",
    "à": "б",
    "â": "в",
    "ã": "г",
    "é": "д",
    "ê": "е",
    "í": "ё",
    "ó": "ж",
    "ô": "з",
    "õ": "и",
    "ú": "й",
    "ü": "к",
    "ç": "л",
    # Uppercase accented
    "Á": "А",
    "À": "Б",
    "Â": "В",
    "Ã": "Г",
    "É": "Д",
    "Ê": "Е",
    "Í": "Ё",
    "Ó": "Ж",
    "Ô": "З",
    "Õ": "И",
    "Ú": "Й",
    "Ü": "К",
    "Ç": "Л",
    # Ordinal indicators
    "º": "м",
    "ª": "н",
}

CP932_TO_PTBR_CHAR: dict[str, str] = {v: k for k, v in PTBR_CHAR_TO_CP932.items()}

# Base fullwidth CP932 letter + diacritic kind for each PT-BR glyph
GLYPH_RECIPES: dict[str, tuple[str, str]] = {
    "á": ("ａ", "lower_acute"),
    "à": ("ａ", "lower_grave"),
    "â": ("ａ", "lower_circumflex"),
    "ã": ("ａ", "lower_tilde"),
    "é": ("ｅ", "lower_acute"),
    "ê": ("ｅ", "lower_circumflex"),
    "í": ("ｉ", "lower_i_acute"),
    "ó": ("ｏ", "lower_acute"),
    "ô": ("ｏ", "lower_circumflex"),
    "õ": ("ｏ", "lower_tilde"),
    "ú": ("ｕ", "lower_acute"),
    "ü": ("ｕ", "lower_diaeresis"),
    "ç": ("ｃ", "cedilla"),
    "Á": ("Ａ", "upper_acute"),
    "À": ("Ａ", "upper_grave"),
    "Â": ("Ａ", "upper_circumflex"),
    "Ã": ("Ａ", "upper_tilde"),
    "É": ("Ｅ", "upper_acute"),
    "Ê": ("Ｅ", "upper_circumflex"),
    "Í": ("Ｉ", "upper_acute"),
    "Ó": ("Ｏ", "upper_acute"),
    "Ô": ("Ｏ", "upper_circumflex"),
    "Õ": ("Ｏ", "upper_tilde"),
    "Ú": ("Ｕ", "upper_acute"),
    "Ü": ("Ｕ", "upper_diaeresis"),
    "Ç": ("Ｃ", "cedilla"),
    "º": ("ｏ", "ord_o"),
    "ª": ("ａ", "ord_a"),
}

# Hand-tuned 4bpp anti-aliased diacritic overlays (hex digits 0-F, '.' = 0)
# Designed to match the stroke weight and 4bpp anti-aliasing of Melty Blood's 8x16 FONT.FNT.
DIACRITIC_OVERLAYS: dict[str, tuple[int, list[str]]] = {
    # Lowercase accents sit on rows 2..4 (leaving row 5 clean above rows 6..12)
    "lower_acute": (
        2,
        [
            "....5E8.",
            "...6FA..",
            "..4C5...",
        ],
    ),
    "lower_grave": (
        2,
        [
            ".8E5....",
            "..AF6...",
            "...5C4..",
        ],
    ),
    "lower_circumflex": (
        2,
        [
            "...AF5..",
            "..D98D..",
            ".69..96.",
        ],
    ),
    "lower_tilde": (
        2,
        [
            "..7EA.5.",
            ".6B5AE8.",
            "........",
        ],
    ),
    "lower_diaeresis": (
        3,
        [
            "..B9.B9.",
            "..B9.B9.",
        ],
    ),
    # Uppercase accents sit on rows 0..1 (leaving row 2 clean above rows 3..12)
    "upper_acute": (
        0,
        [
            "....7FA.",
            "...7EA..",
        ],
    ),
    "upper_grave": (
        0,
        [
            ".AF7....",
            "..AE7...",
        ],
    ),
    "upper_circumflex": (
        0,
        [
            "...DF6..",
            ".7C65C7.",
        ],
    ),
    "upper_tilde": (
        0,
        [
            "..8FB.6.",
            ".6A5BF7.",
        ],
    ),
    "upper_diaeresis": (
        0,
        [
            "..C8.C8.",
            "..C8.C8.",
        ],
    ),
    # Cedilla hook sits on rows 13..15 below c / C (rows 6..12 / 3..12)
    "cedilla": (
        13,
        [
            "...AD...",
            "...5FA..",
            "..8EB...",
        ],
    ),
}

# Standalone 8x16 glyphs for ordinal indicators º and ª
STANDALONE_GLYPHS: dict[str, list[str]] = {
    "ord_o": [
        "........",
        "........",
        "..7FFA..",
        ".B8..9B.",
        ".B8..9B.",
        ".9B..B8.",
        "..AFF7..",
        "........",
        ".8FFFF7.",
        "........",
        "........",
        "........",
        "........",
        "........",
        "........",
        "........",
    ],
    "ord_a": [
        "........",
        "........",
        "..9FFB..",
        ".....9B.",
        "..9FFFB.",
        ".B8..9B.",
        "..BFFFB.",
        "........",
        ".8FFFF7.",
        "........",
        "........",
        "........",
        "........",
        "........",
        "........",
        "........",
    ],
}


def _sjis_code(char: str) -> int:
    raw = char.encode(CP932)
    if len(raw) != 2:
        raise ValueError(f"Caractere nao e CP932 de 2 bytes: {char!r}")
    return (raw[0] << 8) | raw[1]


def _get_glyph_index(font_data: bytearray | bytes, char: str) -> int:
    sjis = _sjis_code(char)
    table_idx = sjis - FONT_SJIS_BASE
    if table_idx < 0 or table_idx * 2 + 2 > FONT_TABLE_SIZE:
        raise ValueError(f"Codigo SJIS fora da tabela do FONT.FNT: 0x{sjis:04X}")
    glyph_idx = struct.unpack_from("<H", font_data, FONT_HEADER_SIZE + table_idx * 2)[0]
    if glyph_idx == 0xFFFF:
        raise ValueError(f"Glifo inexistente no FONT.FNT para {char!r} (0x{sjis:04X})")
    return glyph_idx


def _decode_glyph(font_data: bytearray | bytes, glyph_idx: int) -> list[list[int]]:
    offset = FONT_BITMAP_OFFSET + glyph_idx * GLYPH_BYTES
    raw = font_data[offset : offset + GLYPH_BYTES]
    grid: list[list[int]] = []
    for row in range(GLYPH_HEIGHT):
        row_pixels: list[int] = []
        for col_byte in range(GLYPH_WIDTH // 2):
            byte = raw[row * 4 + col_byte]
            row_pixels.append((byte >> 4) & 0xF)
            row_pixels.append(byte & 0xF)
        grid.append(row_pixels)
    return grid


def _encode_glyph(grid: list[list[int]]) -> bytes:
    out = bytearray(GLYPH_BYTES)
    for row in range(GLYPH_HEIGHT):
        for col_byte in range(GLYPH_WIDTH // 2):
            hi = max(0, min(15, grid[row][col_byte * 2]))
            lo = max(0, min(15, grid[row][col_byte * 2 + 1]))
            out[row * 4 + col_byte] = (hi << 4) | lo
    return bytes(out)


def _parse_pattern(rows: list[str]) -> list[list[int]]:
    parsed: list[list[int]] = []
    for line in rows:
        if len(line) != GLYPH_WIDTH:
            raise ValueError(f"Linha de padrao com largura invalida ({len(line)}): {line!r}")
        parsed.append([0 if ch in (".", " ") else int(ch, 16) for ch in line])
    return parsed


def _blend_overlay(grid: list[list[int]], start_row: int, overlay: list[list[int]]) -> None:
    for dy, row_vals in enumerate(overlay):
        y = start_row + dy
        if 0 <= y < GLYPH_HEIGHT:
            for x, val in enumerate(row_vals):
                if val > grid[y][x]:
                    grid[y][x] = val


def _build_accented_glyph(font_data: bytearray | bytes, pt_char: str) -> bytes:
    base_char, kind = GLYPH_RECIPES[pt_char]
    if kind in STANDALONE_GLYPHS:
        return _encode_glyph(_parse_pattern(STANDALONE_GLYPHS[kind]))

    base_idx = _get_glyph_index(font_data, base_char)
    grid = _decode_glyph(font_data, base_idx)

    if kind == "lower_i_acute":
        # Clear the dot of 'i' (rows 0..5) before placing the acute accent
        for y in range(6):
            grid[y] = [0] * GLYPH_WIDTH
        start_row, rows = DIACRITIC_OVERLAYS["lower_acute"]
        _blend_overlay(grid, start_row, _parse_pattern(rows))
    else:
        start_row, rows = DIACRITIC_OVERLAYS[kind]
        _blend_overlay(grid, start_row, _parse_pattern(rows))

    return _encode_glyph(grid)


def patch_font_file(font_path: str | Path) -> int:
    path = Path(font_path)
    data = bytearray(path.read_bytes())
    if len(data) < FONT_BITMAP_OFFSET:
        raise ValueError(f"FONT.FNT invalido ou truncado: {path}")

    patched = 0
    for pt_char, target_cp932_char in PTBR_CHAR_TO_CP932.items():
        target_idx = _get_glyph_index(data, target_cp932_char)
        glyph_bytes = _build_accented_glyph(data, pt_char)
        offset = FONT_BITMAP_OFFSET + target_idx * GLYPH_BYTES
        data[offset : offset + GLYPH_BYTES] = glyph_bytes
        patched += 1

    path.write_bytes(bytes(data))
    return patched


def render_preview_png(font_path: str | Path, output_png: str | Path) -> Path:
    from PIL import Image

    data = Path(font_path).read_bytes()

    def char_to_grid(ch: str) -> list[list[int]]:
        if ch == " ":
            return [[0] * GLYPH_WIDTH for _ in range(GLYPH_HEIGHT)]
        mapped = PTBR_CHAR_TO_CP932.get(ch)
        if mapped is not None:
            idx = _get_glyph_index(data, mapped)
            return _decode_glyph(data, idx)
        code = ord(ch)
        if 0x21 <= code <= 0x7E:
            fw = chr(code + 0xFEE0)
            idx = _get_glyph_index(data, fw)
            return _decode_glyph(data, idx)
        idx = _get_glyph_index(data, ch)
        return _decode_glyph(data, idx)

    lines = [
        "PT-BR ACCENTED GLYPHS (8x16 4bpp):",
        "á à â ã é ê í ó ô õ ú ü ç",
        "Á À Â Ã É Ê Í Ó Ô Õ Ú Ü Ç º ª",
        "",
        "Nao posso acreditar! Voce esta bem?",
        "Não posso acreditar! Você está bem?",
        "Ação, coração, ilusão, órgão, ônibus!",
        "É fácil dizer... Até amanhã, Shiki!",
        "Às vezes, só a percepção da morte...",
        "1º lugar, 2ª opção, ÇÃO / ÁGUA / ÊXITO",
    ]

    scale = 3
    pad_x = 12
    pad_y = 12
    line_h = (GLYPH_HEIGHT + 4) * scale
    max_cols = max(len(line) for line in lines)
    img_w = pad_x * 2 + max_cols * GLYPH_WIDTH * scale
    img_h = pad_y * 2 + len(lines) * line_h

    img = Image.new("RGB", (img_w, img_h), (18, 20, 32))
    pixels = img.load()

    for line_i, line in enumerate(lines):
        base_y = pad_y + line_i * line_h
        for char_i, ch in enumerate(line):
            base_x = pad_x + char_i * GLYPH_WIDTH * scale
            grid = char_to_grid(ch)
            for gy in range(GLYPH_HEIGHT):
                for gx in range(GLYPH_WIDTH):
                    level = grid[gy][gx]
                    if level == 0:
                        continue
                    # White text blended over dark blue-black VN textbox background
                    alpha = level / 15.0
                    r = int(18 + (255 - 18) * alpha)
                    g = int(20 + (255 - 20) * alpha)
                    b = int(32 + (255 - 32) * alpha)
                    for sy in range(scale):
                        for sx in range(scale):
                            pixels[base_x + gx * scale + sx, base_y + gy * scale + sy] = (r, g, b)

    out_path = Path(output_png)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    return out_path
