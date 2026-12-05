import shutil
import sys
import zipfile

src, dst, menu = sys.argv[1:4]
shutil.copyfile(src, dst)
with zipfile.ZipFile(dst, "a", compression=zipfile.ZIP_STORED) as z:
    names = set(z.namelist())
    if "override/" not in names:
        z.writestr(zipfile.ZipInfo("override/"), b"")
    z.write(menu, "override/UI.MENU")
with zipfile.ZipFile(dst) as z:
    print([(i.filename, i.file_size, i.compress_type) for i in z.infolist() if i.filename.startswith("override")])
    print("entries:", len(z.infolist()))
