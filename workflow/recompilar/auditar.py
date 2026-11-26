"""Auditoria completa do projeto Melty Blood PT-BR.

Uso:
    python workflow/recompilar/auditar.py [caminho_do_data04.p]

Verifica:
- editavel/ e editavel_claude/ sincronizados
- quantidade de blocos de texto igual ao original em inglês
- comandos do script intactos
- todo caractere do data04.p compilado tem glifo no FONT.FNT
- contagem de acentos e progresso geral
"""
from __future__ import annotations

import hashlib
import struct
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "recompilar" / "_internal"))

import melty_archive as ma  # noqa: E402
import melty_text as mt  # noqa: E402

PT_ACCENTS = set("áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇºª")
TECH_FILES = {"BG15_N.TXT", "BG15INFO_N.TXT", "BG15S_N.TXT"}


def blocks(path: Path) -> list[list[str]]:
    lines = mt.split_script_lines(path.read_text(encoding="utf-8-sig"))
    return [seg for is_text, seg in mt._split_segments(lines) if is_text]


def commands(path: Path) -> list[list[str]]:
    lines = mt.split_script_lines(path.read_text(encoding="utf-8-sig"))
    return [seg for is_text, seg in mt._split_segments(lines) if not is_text]


def main() -> int:
    archive = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "saida" / "data04.p"
    orig_dir = ROOT / "_originals_en"
    edit_dir = ROOT / "editavel" / "texto_utf8"
    claude_dir = ROOT / "editavel_claude" / "texto_utf8"
    errors: list[str] = []

    print(f"Arquivo auditado: {archive}")
    print(f"SHA-256: {hashlib.sha256(archive.read_bytes()).hexdigest()}")

    total_blocks = done_blocks = 0
    narrative = [p for p in sorted(orig_dir.glob("*.TXT")) if p.name not in TECH_FILES]

    with tempfile.TemporaryDirectory() as td:
        ma.extract_archive(archive, td)
        stage = Path(td)
        fnt = (stage / "FONT.FNT").read_bytes()
        table = struct.unpack("<" + str(0xFDFE // 2) + "H", fnt[8 : 8 + 0xFDFE])

        missing: Counter = Counter()
        total_accents = 0
        for orig in narrative:
            name = orig.name
            ed, cl = edit_dir / name, claude_dir / name
            if ed.read_bytes() != cl.read_bytes():
                errors.append(f"{name}: editavel e editavel_claude divergem")
            ob, eb = blocks(orig), blocks(ed)
            total_blocks += len(ob)
            if len(ob) != len(eb):
                errors.append(f"{name}: blocos {len(eb)} != original {len(ob)}")
            else:
                done_blocks += sum(1 for a, b in zip(ob, eb) if a != b)
            if commands(orig) != commands(ed):
                errors.append(f"{name}: linhas de comando alteradas")

            raw = (stage / name).read_bytes().decode("cp932")
            total_accents += sum(1 for c in mt.to_editable_text(raw) if c in PT_ACCENTS)
            for line in mt.split_script_lines(raw):
                if not line.strip() or mt.is_command_line(line):
                    continue
                for ch in line:
                    if ch == "\\":
                        continue
                    b = ch.encode("cp932")
                    if len(b) != 2:
                        missing[(name, ch)] += 1
                        continue
                    idx = ((b[0] << 8) | b[1]) - 0x8100
                    if idx < 0 or idx >= len(table) or table[idx] == 0xFFFF:
                        missing[(name, ch)] += 1
        for (name, ch), n in missing.items():
            errors.append(f"{name}: glifo ausente {ch!r} ({n}x)")

    print(f"Scripts narrativos: {len(narrative)}")
    print(f"Blocos alterados vs. inglês: {done_blocks}/{total_blocks} ({done_blocks / total_blocks:.2%})")
    print(f"Caracteres acentuados no data04.p: {total_accents}")
    if errors:
        print(f"\nFALHOU com {len(errors)} problema(s):")
        for e in errors:
            print("  -", e)
        return 1
    print("\nOK: 0 erros, 0 glifos ausentes, comandos e blocos íntegros.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
