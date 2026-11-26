from __future__ import annotations

import io
import struct
from pathlib import Path


LLIF_MAGIC = b"LLIF"
LLIF_HEADER_SIZE = 0x44


def decode_ex3_to_bmp(data: bytes) -> tuple[str, bytes]:
    if len(data) < LLIF_HEADER_SIZE or data[:4] != LLIF_MAGIC:
        raise ValueError("Arquivo nao possui cabecalho LLIF valido.")

    orig_name = data[4:0x40].split(b"\x00", 1)[0].decode("cp932", errors="replace")
    uncompressed_size = struct.unpack_from("<I", data, 0x40)[0]
    src = data[LLIF_HEADER_SIZE:]
    in_len = len(src)

    out = bytearray()
    pos = 0

    def next_byte() -> int:
        nonlocal pos
        if pos >= in_len:
            return 0
        b = src[pos]
        pos += 1
        return b

    if in_len <= 1:
        return orig_name, bytes(out)

    count = next_byte()
    while pos < in_len:
        left = list(range(256))
        right = [0] * 256
        c = 0
        while True:
            if count > 127:
                c += count - 127
                count = 0
            if c >= 256:
                break
            for _ in range(count + 1):
                if c >= 256:
                    break
                b = next_byte()
                left[c] = b
                if b != c:
                    right[c] = next_byte()
                c += 1
            if c >= 256:
                break
            count = next_byte()

        block_size = (next_byte() << 8) | next_byte()
        stack: list[int] = []
        while True:
            if stack:
                ch = stack.pop()
            else:
                if block_size == 0:
                    break
                block_size -= 1
                ch = next_byte()
            if ch == left[ch]:
                out.append(ch)
            else:
                stack.append(right[ch])
                stack.append(left[ch])

        if pos < in_len:
            count = next_byte()

    return orig_name, bytes(out[:uncompressed_size])


def encode_bmp_to_ex3(bmp_bytes: bytes, orig_name: str) -> bytes:
    # Uncompressed-block LLIF/BPE (100% compatible with mb.exe 0x00424a20):
    # Each block uses identity table (count=255 -> skip 128, count=255 -> skip 128 -> c=256)
    # followed by 16-bit BE block size (<= 65535) and literal bytes.
    header = bytearray(LLIF_HEADER_SIZE)
    header[0:4] = LLIF_MAGIC
    raw_name = orig_name.encode("cp932", errors="ignore")[:59]
    header[4 : 4 + len(raw_name)] = raw_name
    struct.pack_into("<I", header, 0x40, len(bmp_bytes))

    out = bytearray(header)
    max_block = 0xFFFF
    for offset in range(0, len(bmp_bytes), max_block):
        chunk = bmp_bytes[offset : offset + max_block]
        # Identity table: 255 skips 128 (c=128), reads 1 identity entry (left[128]=128 -> c=129),
        # then 254 skips 127 (c=256 -> break).
        out.append(255)
        out.append(128)
        out.append(254)
        out.extend(struct.pack(">H", len(chunk)))
        out.extend(chunk)
    return bytes(out)


def ex3_to_png(ex3_path: str | Path, png_path: str | Path) -> tuple[str, tuple[int, int]]:
    from PIL import Image

    orig_name, bmp_bytes = decode_ex3_to_bmp(Path(ex3_path).read_bytes())
    img = Image.open(io.BytesIO(bmp_bytes))
    out_path = Path(png_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    return orig_name, img.size
