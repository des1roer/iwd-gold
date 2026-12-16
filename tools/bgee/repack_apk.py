import re
import shutil
import struct
import sys
import zipfile

SIG_RE = re.compile(r"META-INF/[^/]+\.(SF|RSA|DSA|EC|MF)$")
TARGET_SDK_ATTR = 0x01010270


def patch_target_sdk(axml, new_value):
    data = bytearray(axml)
    res_ids = []
    pos = 8
    patched = 0
    while pos < len(data):
        ctype, hsize, csize = struct.unpack_from("<HHI", data, pos)
        if ctype == 0x0180:
            n = (csize - hsize) // 4
            res_ids = list(struct.unpack_from("<%dI" % n, data, pos + hsize))
        elif ctype == 0x0102:
            attr_start, attr_size, attr_count = struct.unpack_from("<HHH", data, pos + 16 + 8)
            base = pos + 16 + attr_start
            for i in range(attr_count):
                a = base + i * attr_size
                name_idx = struct.unpack_from("<I", data, a + 4)[0]
                if name_idx < len(res_ids) and res_ids[name_idx] == TARGET_SDK_ATTR:
                    dtype = data[a + 15]
                    old = struct.unpack_from("<I", data, a + 16)[0]
                    assert dtype == 0x10, dtype
                    struct.pack_into("<I", data, a + 16, new_value)
                    print("targetSdkVersion", old, "->", new_value)
                    patched += 1
        pos += csize
    assert patched == 1, patched
    return bytes(data)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    target = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != "-" else None
    keep_sig = "--keep-sig" in sys.argv
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w") as zout:
        for info in zin.infolist():
            if SIG_RE.match(info.filename) and not keep_sig:
                continue
            ni = zipfile.ZipInfo(info.filename, info.date_time)
            ni.compress_type = info.compress_type
            ni.external_attr = info.external_attr
            if info.filename == "AndroidManifest.xml" and target is not None:
                zout.writestr(ni, patch_target_sdk(zin.read(info), target))
                continue
            with zin.open(info) as fi, zout.open(ni, "w", force_zip64=info.file_size > 0x7FFFFFFF) as fo:
                shutil.copyfileobj(fi, fo, 1 << 20)
    print("written", dst)


main()
