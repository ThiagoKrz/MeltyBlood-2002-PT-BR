from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import struct


DECRYPTION_KEY = 0xE3DF59AC
ENTRY_SIZE = 68
NAME_FIELD_SIZE = 60
SUPPORTED_PREFIX = "data0"
DATA_CRYPT_LIMIT = 0x2173


@dataclass(frozen=True)
class ArchiveEntry:
    index: int
    name: str
    start: int
    size: int
    raw_name: bytes


def _decode_name(raw_name: bytes, index: int) -> str:
    data = bytearray(raw_name)
    for char_index in range(min(59, len(data))):
        data[char_index] ^= (index * char_index * 3 + 61) & 0xFF
    name_bytes = bytes(data).split(b"\x00", 1)[0]
    return name_bytes.decode("cp932")


def _encode_name(name: str, index: int) -> bytes:
    encoded = bytearray(NAME_FIELD_SIZE)
    raw_name = name.encode("cp932")
    if len(raw_name) >= NAME_FIELD_SIZE:
        raise ValueError(f"Nome de arquivo grande demais para o indice: {name}")
    encoded[: len(raw_name)] = raw_name
    for char_index in range(59):
        encoded[char_index] ^= (index * char_index * 3 + 61) & 0xFF
    return bytes(encoded)


def read_archive_entries(archive_path: str | Path) -> tuple[bytes, list[ArchiveEntry]]:
    path = Path(archive_path)
    data = path.read_bytes()
    if len(data) < 8:
        raise ValueError(f"Arquivo invalido: {path}")
    if not path.name.lower().startswith(SUPPORTED_PREFIX) or path.suffix.lower() != ".p":
        raise ValueError(f"Arquivo nao parece ser um pacote Melty Blood: {path.name}")

    header = data[:4]
    file_count = struct.unpack_from("<I", data, 4)[0] ^ DECRYPTION_KEY
    index_offset = 8
    entries: list[ArchiveEntry] = []

    for entry_index in range(file_count):
        entry_offset = index_offset + entry_index * ENTRY_SIZE
        entry_data = data[entry_offset : entry_offset + ENTRY_SIZE]
        if len(entry_data) != ENTRY_SIZE:
            raise ValueError(f"Indice truncado no pacote {path}")
        name = _decode_name(entry_data[:NAME_FIELD_SIZE], entry_index)
        start = struct.unpack_from("<I", entry_data, 60)[0]
        size = struct.unpack_from("<I", entry_data, 64)[0] ^ DECRYPTION_KEY
        entries.append(ArchiveEntry(entry_index, name, start, size, entry_data[:NAME_FIELD_SIZE]))

    return header, entries


def _crypt_payload(payload: bytes, file_name: str) -> bytes:
    key = file_name.encode("cp932")
    key_length = len(key)
    limit = min(len(payload), DATA_CRYPT_LIMIT)
    if key_length == 0 or limit == 0:
        return payload

    buffer = bytearray(payload)
    for index in range(limit):
        buffer[index] ^= (key[index % key_length] + index + 3) & 0xFF
    return bytes(buffer)


def extract_archive(archive_path: str | Path, output_dir: str | Path) -> int:
    archive = Path(archive_path)
    output_root = Path(output_dir)
    output_root.mkdir(parents=True, exist_ok=True)

    data = archive.read_bytes()
    _, entries = read_archive_entries(archive)
    for entry in entries:
        destination = output_root / entry.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        payload = data[entry.start : entry.start + entry.size]
        destination.write_bytes(_crypt_payload(payload, entry.name))
    return len(entries)


def repack_archive(template_archive: str | Path, stage_dir: str | Path, output_archive: str | Path) -> int:
    template_path = Path(template_archive)
    stage_root = Path(stage_dir)
    output_path = Path(output_archive)

    header, entries = read_archive_entries(template_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    file_payloads: list[bytes] = []
    current_offset = 8 + len(entries) * ENTRY_SIZE
    index_blob = bytearray()

    for entry in entries:
        source_path = stage_root / entry.name
        if not source_path.is_file():
            raise FileNotFoundError(f"Arquivo ausente no stage: {entry.name}")
        payload = _crypt_payload(source_path.read_bytes(), entry.name)
        file_payloads.append(payload)
        index_blob.extend(entry.raw_name)
        index_blob.extend(struct.pack("<I", current_offset))
        index_blob.extend(struct.pack("<I", len(payload) ^ DECRYPTION_KEY))
        current_offset += len(payload)

    out = bytearray()
    out.extend(header)
    out.extend(struct.pack("<I", len(entries) ^ DECRYPTION_KEY))
    out.extend(index_blob)
    for payload in file_payloads:
        out.extend(payload)

    output_path.write_bytes(bytes(out))
    return len(entries)
