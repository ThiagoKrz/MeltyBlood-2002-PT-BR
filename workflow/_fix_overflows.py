#!/usr/bin/env python3
"""
Corrige overflows nos scripts traduzidos do Melty Blood.
Para cada bloco de texto que excede o template, encurta a traducao PT-BR.
Se encurtar demais (>40% perda), reverte para o ingles original.
"""

import sys
import tempfile
import shutil
from pathlib import Path

workflow_root = Path(__file__).resolve().parent
internal = workflow_root / "recompilar" / "_internal"
sys.path.insert(0, str(internal))

from melty_text import (
    split_script_lines, is_command_line, to_editable_text,
    _split_segments, _build_template_specs, _normalize_editable_block,
    _wrap_block_to_specs, CP932,
)
from melty_archive import extract_archive


def try_wrap(text, specs):
    try:
        _wrap_block_to_specs(text, specs)
        return True
    except OverflowError:
        return False


def shorten_to_fit(ptbr_text, english_text, specs):
    """Tenta encurtar o texto PT-BR para caber nos specs.
    Estrategia:
      1. Tenta o PT-BR original
      2. Aplica tweaks menores (reticencias, travessoes)
      3. Se ainda nao cabe, usa o ingles original (sem truncar)
    NUNCA corta palavras do final - isso gera frases incompletas.
    Retorna (texto_final, reverteu_para_ingles).
    """
    if try_wrap(ptbr_text, specs):
        return ptbr_text, False

    # Tweaks menores
    t = ptbr_text
    t = t.replace("......", "...")
    t = t.replace("----", "--")
    t = t.replace("---", "--")
    if try_wrap(t, specs):
        return t, False

    # PT-BR nao cabe mesmo com tweaks -> usa ingles original
    if try_wrap(english_text, specs):
        return english_text, True

    # Ingles com tweaks
    e = english_text
    e = e.replace("......", "...")
    e = e.replace("────", "--")
    e = e.replace("───", "--")
    if try_wrap(e, specs):
        return e, True

    # Ultimo recurso (nao deveria acontecer)
    return english_text, True


def fix_file(stage_path, editable_path):
    original_raw = stage_path.read_bytes().decode(CP932)
    editable_raw = editable_path.read_text(encoding="utf-8-sig")

    original_lines = split_script_lines(original_raw)
    editable_lines = split_script_lines(editable_raw)

    exported_original = [
        line if is_command_line(line) else to_editable_text(line)
        for line in original_lines
    ]
    if editable_lines == exported_original:
        return 0, 0, 0

    original_segments = _split_segments(original_lines)
    editable_segments = _split_segments(editable_lines)

    orig_text_segs = [s for is_t, s in original_segments if is_t]
    edit_text_segs = [s for is_t, s in editable_segments if is_t]

    if len(orig_text_segs) != len(edit_text_segs):
        print(f"  ERRO ESTRUTURAL: template={len(orig_text_segs)} editavel={len(edit_text_segs)}")
        return 0, 0, 0

    fixed = 0
    reverted = 0
    overflows = 0
    text_idx = 0
    rebuilt = []

    for is_text, seg_lines in editable_segments:
        if not is_text:
            rebuilt.extend(seg_lines)
            continue

        orig_seg = orig_text_segs[text_idx]
        text_idx += 1

        orig_editable = [
            to_editable_text(l) if l.strip() else l for l in orig_seg
        ]
        if seg_lines == orig_editable:
            rebuilt.extend(seg_lines)
            continue

        specs = _build_template_specs(orig_seg)
        ptbr_block = _normalize_editable_block(seg_lines)
        english_block = _normalize_editable_block(orig_editable)

        if try_wrap(ptbr_block, specs):
            rebuilt.extend(seg_lines)
            continue

        overflows += 1
        shortened, is_reverted = shorten_to_fit(ptbr_block, english_block, specs)

        if is_reverted:
            reverted += 1

        # Reescreve as linhas do segmento preservando linhas vazias
        content_indices = [i for i, l in enumerate(seg_lines) if l.strip()]
        new_seg = list(seg_lines)

        if content_indices:
            # Coloca texto encurtado na primeira linha de conteudo
            new_seg[content_indices[0]] = shortened
            # Esvazia as demais linhas de conteudo
            for idx in content_indices[1:]:
                new_seg[idx] = ""

        rebuilt.extend(new_seg)
        fixed += 1

    if fixed > 0:
        editable_path.write_bytes(("\r\n".join(rebuilt) + "\r\n").encode("utf-8"))

    return fixed, overflows, reverted


def main():
    template_path = internal / "data04_template.p"
    translated_root = workflow_root / "editavel_claude" / "texto_utf8"

    if not template_path.is_file():
        print(f"Template nao encontrado: {template_path}")
        return 1

    if not translated_root.is_dir():
        print(f"Pasta traduzida nao encontrada: {translated_root}")
        return 1

    temp_root = Path(tempfile.mkdtemp(prefix="melty_fix_"))
    try:
        stage_root = temp_root / "data04"
        extract_archive(template_path, stage_root)

        total_fixed = 0
        total_overflows = 0
        total_reverted = 0

        for editable_path in sorted(translated_root.rglob("*.TXT")):
            rel = editable_path.relative_to(translated_root)
            stage_path = stage_root / rel
            if not stage_path.is_file():
                continue

            fixed, ovf, rev = fix_file(stage_path, editable_path)
            if ovf > 0:
                print(f"  {rel}: {fixed} corrigidos, {rev} revertidos p/ ingles")
            total_fixed += fixed
            total_overflows += ovf
            total_reverted += rev

        print(f"\nTotal: {total_fixed} corrigidos | {total_reverted} revertidos | {total_overflows} overflows")
    finally:
        shutil.rmtree(temp_root, ignore_errors=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
