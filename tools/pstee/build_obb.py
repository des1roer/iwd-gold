import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from obbzip import open_archive

src, dst, menu = sys.argv[1:4]
menu_data = open(menu, "rb").read()
stamp = (2021, 10, 27, 23, 51, 0)

zin = open_archive(src)
names = [n for n in zin.namelist() if not n.startswith("override/")]
with zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED, allowZip64=True) as zout:
    for name in names:
        info = zipfile.ZipInfo(name, stamp)
        info.compress_type = zipfile.ZIP_STORED
        if name.endswith("/"):
            zout.writestr(info, b"")
        else:
            zout.writestr(info, zin.read(name))
    zout.writestr(zipfile.ZipInfo("override/", stamp), b"")
    zout.writestr(zipfile.ZipInfo("override/UI.MENU", stamp), menu_data)

with zipfile.ZipFile(dst) as z:
    out = z.infolist()
    print("entries", len(out), "size", os.path.getsize(dst))
    assert z.read("override/UI.MENU") == menu_data
    print("override ok", len(menu_data))
