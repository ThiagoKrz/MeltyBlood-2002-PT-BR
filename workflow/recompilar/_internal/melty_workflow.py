from __future__ import annotations

import argparse
import hashlib
import io
import shutil
import tempfile
from pathlib import Path

from melty_archive import extract_archive, repack_archive
from melty_ex3 import encode_bmp_to_ex3
from melty_font import patch_font_file
from melty_text import BASIC_SAFE_PROFILE, compile_texts, export_texts


def patch_images(stage_root: Path, images_root: Path) -> int:
    if not images_root.is_dir():
        return 0
    from PIL import Image

    patched = 0
    for png_path in sorted(images_root.glob("*.png")):
        ex3_path = stage_root / f"{png_path.stem}.EX3"
        if not ex3_path.is_file():
            continue
        raw_orig = ex3_path.read_bytes()
        orig_name = raw_orig[4:0x40].split(b"\x00", 1)[0].decode("cp932", errors="replace")
        buf = io.BytesIO()
        Image.open(png_path).convert("RGB").save(buf, format="BMP")
        ex3_path.write_bytes(encode_bmp_to_ex3(buf.getvalue(), orig_name))
        patched += 1
    return patched


def ensure_clean_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def refresh_workflow_from_archive(root: Path, archive_path: Path) -> Path:
    internal_root = root / "recompilar" / "_internal"
    template_path = internal_root / "data04_template.p"
    text_root = root / "editavel" / "texto_utf8"

    internal_root.mkdir(parents=True, exist_ok=True)
    text_root.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(archive_path, template_path)

    temp_root = Path(tempfile.mkdtemp(prefix="melty_refresh_"))
    try:
        extracted_root = temp_root / "data04"
        extract_archive(template_path, extracted_root)
        ensure_clean_dir(text_root)
        export_texts(extracted_root, text_root)
    finally:
        shutil.rmtree(temp_root, ignore_errors=True)

    return template_path


def build_data04(root: Path, unsafe: bool = False) -> tuple[Path, list[str]]:
    internal_root = root / "recompilar" / "_internal"
    template_path = internal_root / "data04_template.p"
    text_root = root / "editavel" / "texto_utf8"
    output_root = root / "saida"
    output_path = output_root / "data04.p"
    overflow_report = output_root / "build_report_overflow.txt"
    validation_report = output_root / "validacao.txt"

    if not template_path.is_file():
        raise FileNotFoundError(
            "Template do data04 nao encontrado. Rode primeiro com -RefreshFromInstaller ou -RefreshFromArchive."
        )
    if not text_root.is_dir():
        raise FileNotFoundError(
            "Pasta editavel texto_utf8 nao encontrada. Rode primeiro com -RefreshFromInstaller ou -RefreshFromArchive."
        )

    temp_root = Path(tempfile.mkdtemp(prefix="melty_build_"))
    try:
        stage_root = temp_root / "data04"
        extract_archive(template_path, stage_root)
        font_path = stage_root / "FONT.FNT"
        if font_path.is_file():
            patch_font_file(font_path)
        patch_images(stage_root, root / "editavel" / "imagens")
        _, overflows = compile_texts(
            stage_root,
            text_root,
            BASIC_SAFE_PROFILE,
            unsafe_passthrough=unsafe,
        )

        output_root.mkdir(parents=True, exist_ok=True)
        if overflows and not unsafe:
            lines = [
                f"{overflow.relative_path} | bloco {overflow.block_index} | larguras {list(overflow.widths)} | {overflow.text}"
                for overflow in overflows
            ]
            overflow_report.write_text("\n".join(lines) + "\n", encoding="utf-8")
            raise ValueError(
                "Existem blocos de texto que nao cabem no template original. "
                f"Veja {overflow_report}"
            )

        if overflows and unsafe:
            lines = [
                f"{overflow.relative_path} | bloco {overflow.block_index} | larguras {list(overflow.widths)} | {overflow.text}"
                for overflow in overflows
            ]
            overflow_report.write_text("\n".join(lines) + "\n", encoding="utf-8")
        elif overflow_report.exists():
            overflow_report.unlink()

        repack_archive(template_path, stage_root, output_path)

        template_hash = hash_file(template_path)
        output_hash = hash_file(output_path)
        validation_lines = [
            f"template_sha256={template_hash}",
            f"output_sha256={output_hash}",
            f"byte_equal={(template_hash == output_hash)}",
        ]
        validation_report.write_bytes(("\r\n".join(validation_lines) + "\r\n").encode("utf-8"))
    finally:
        shutil.rmtree(temp_root, ignore_errors=True)

    return output_path, []


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Workflow limpo do data04 do Melty Blood")
    parser.add_argument("--root", required=True, help="Pasta workflow")
    parser.add_argument("--refresh-from-archive", help="Reconstroi o workflow a partir de um data04.p")
    parser.add_argument("--build", action="store_true", help="Recompila workflow/saida/data04.p")
    parser.add_argument("--unsafe", action="store_true", help="Nao barra por overflow e preserva as quebras do TXT editado")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()

    if args.refresh_from_archive:
        refresh_workflow_from_archive(root, Path(args.refresh_from_archive).resolve())
        print(f"Workflow reextraido a partir do arquivo: {Path(args.refresh_from_archive).resolve()}")

    if args.build:
        output_path, _ = build_data04(root, unsafe=args.unsafe)
        print(f"Build concluido: {output_path}")

    if not args.refresh_from_archive and not args.build:
        parser.error("Nenhuma acao foi solicitada.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
