import os
import shutil
import sys
import zipfile

src, dst, menu, victim = sys.argv[1:5]
pad_name = "zzpad.bin"
stamp = (2021, 10, 27, 23, 51, 0)
target = os.path.getsize(src)
menu_data = open(menu, "rb").read()

with zipfile.ZipFile(src) as z:
    names = set(z.namelist())
assert victim in names, victim
assert "override/UI.MENU" not in names


def build(pad_len):
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED) as zout:
        for info in zin.infolist():
            if info.filename == victim:
                continue
            ni = zipfile.ZipInfo(info.filename, info.date_time)
            ni.compress_type = zipfile.ZIP_STORED
            ni.external_attr = info.external_attr
            if info.is_dir():
                zout.writestr(ni, b"")
            else:
                with zin.open(info) as fi, zout.open(ni, "w") as fo:
                    shutil.copyfileobj(fi, fo, 1 << 20)
        if "override/" not in names:
            zout.writestr(zipfile.ZipInfo("override/", stamp), b"")
        zout.writestr(zipfile.ZipInfo("override/UI.MENU", stamp), menu_data)
        if pad_len is not None:
            zout.writestr(zipfile.ZipInfo(pad_name, stamp), b"\0" * pad_len)
    return os.path.getsize(dst)


base = build(None)
overhead = 30 + 46 + 2 * len(pad_name)
pad = target - base - overhead
assert pad > 0, pad
size = build(pad)
print("target", target, "base", base, "pad", pad, "result", size)
assert size == target
with zipfile.ZipFile(dst) as z:
    assert z.testzip() is None
    assert z.read("override/UI.MENU") == menu_data
    print("override entries:", [(i.filename, i.file_size) for i in z.infolist() if i.filename.startswith("override")])
