import struct
import sys

path = sys.argv[1]
with open(path, "rb") as f:
    f.seek(0, 2)
    size = f.tell()
    f.seek(max(0, size - 70000))
    tail = f.read()
    eocd = tail.rfind(b"PK\x05\x06")
    cd_offset = struct.unpack_from("<I", tail, eocd + 16)[0]
    loc = tail.rfind(b"PK\x06\x07")
    if cd_offset == 0xFFFFFFFF and loc >= 0:
        z64_off = struct.unpack_from("<Q", tail, loc + 8)[0]
        f.seek(z64_off)
        rec = f.read(56)
        cd_offset = struct.unpack_from("<Q", rec, 48)[0]
    f.seek(cd_offset - 24)
    footer = f.read(24)
    block_size = struct.unpack_from("<Q", footer, 0)[0]
    print("size", size, "cd_offset", cd_offset, "magic", footer[8:])
    if footer[8:] != b"APK Sig Block 42":
        print("no APK signing block")
        sys.exit(1)
    f.seek(cd_offset - block_size - 8)
    block = f.read(block_size + 8)
    pos = 8
    names = {0x7109871A: "v2", 0xF05368C0: "v3", 0x1B93AD61: "v3.1", 0x42726577: "padding", 0x6DFF800D: "source-stamp"}
    while pos < len(block) - 24:
        ln, bid = struct.unpack_from("<QI", block, pos)
        print("block", hex(bid), names.get(bid, "?"), ln)
        pos += 8 + ln
