import os
import sys
import zipfile

dst, patch_obb, main_obb = sys.argv[1:4]
entries = [
    ("patch.5546.com.beamdog.icewinddale.obb", patch_obb, (2025, 9, 3, 20, 49, 30)),
    ("main.5546.com.beamdog.icewinddale.obb", main_obb, (2025, 9, 3, 20, 49, 8)),
]
with zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED) as z:
    for name, path, dt in entries:
        info = zipfile.ZipInfo(name, dt)
        info.compress_type = zipfile.ZIP_STORED
        info.file_size = os.path.getsize(path)
        with open(path, "rb") as fi, z.open(info, "w", force_zip64=False) as fo:
            while chunk := fi.read(1 << 22):
                fo.write(chunk)
with zipfile.ZipFile(dst) as z:
    for i in z.infolist():
        print(i.filename, i.file_size, i.header_offset, i.flag_bits, len(i.extra))
