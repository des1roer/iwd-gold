import os
import re
import shutil
import sys
import zipfile

SIG_RE = re.compile(r"META-INF/[^/]+\.(SF|RSA|DSA|EC|MF)$")
zipfile.ZIP64_LIMIT = 0xFFFFFFFE

src, dst, entry, replacement = sys.argv[1:5]

with zipfile.ZipFile(src) as zin:
    info = zin.getinfo(entry)
    assert info.compress_type == zipfile.ZIP_STORED
    assert info.file_size == os.path.getsize(replacement), (info.file_size, os.path.getsize(replacement))
    with zipfile.ZipFile(dst, "w") as zout:
        for info in zin.infolist():
            if SIG_RE.match(info.filename):
                continue
            ni = zipfile.ZipInfo(info.filename, info.date_time)
            ni.compress_type = info.compress_type
            ni.external_attr = info.external_attr
            source = open(replacement, "rb") if info.filename == entry else zin.open(info)
            with source as fi, zout.open(ni, "w", force_zip64=info.file_size > 0x7FFFFFFF) as fo:
                shutil.copyfileobj(fi, fo, 1 << 22)

with open(dst, "rb") as f:
    f.seek(-22, 2)
    assert f.read(4) == b"PK\x05\x06", "zip64 or trailing comment: zipalign would reject it"
with zipfile.ZipFile(dst) as z:
    with z.open(entry) as fi, open(replacement, "rb") as fr:
        while True:
            a, b = fi.read(1 << 22), fr.read(1 << 22)
            assert a == b
            if not a:
                break
    print("written", dst, os.path.getsize(dst), "entries", len(z.infolist()))
