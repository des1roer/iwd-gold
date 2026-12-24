import struct
import sys
import zipfile

ITM = 0x3ED


def read_key(main_obb):
    with zipfile.ZipFile(main_obb) as z:
        key = z.read("chitin.key")
    sig, ver, n_bif, n_res, off_bif, off_res = struct.unpack_from("<4s4sIIII", key, 0)
    bifs = []
    for i in range(n_bif):
        length, name_off, name_len, loc = struct.unpack_from("<IIHH", key, off_bif + i * 12)
        bifs.append(key[name_off:name_off + name_len].rstrip(b"\0").decode())
    res = []
    for i in range(n_res):
        name, rtype, locator = struct.unpack_from("<8sHI", key, off_res + i * 14)
        if rtype != ITM:
            continue
        name = name.rstrip(b"\0").decode("latin1").upper()
        res.append((name, bifs[locator >> 20], locator & 0x3FFF))
    return res


def read_tlk(patch_obb, lang):
    with zipfile.ZipFile(patch_obb) as z:
        data = z.read(f"lang/{lang}/dialog.tlk")
    count, str_off = struct.unpack_from("<II", data, 0x0A)
    out = []
    for i in range(count):
        off, length = struct.unpack_from("<II", data, 0x12 + i * 26 + 18)
        raw = data[str_off + off:str_off + off + length]
        out.append(raw)
    return out


def main(main_obb, patch_obb, lang):
    res = read_key(main_obb)
    tlk = read_tlk(patch_obb, lang)
    by_bif = {}
    for name, bif, idx in res:
        by_bif.setdefault(bif, []).append((name, idx))
    rows = []
    with zipfile.ZipFile(main_obb) as z, zipfile.ZipFile(patch_obb) as zp:
        available = set(z.namelist())
        patched = set(zp.namelist())
        for bif_name, items in by_bif.items():
            entry = bif_name.replace("\\", "/")
            if entry in patched:
                bif = zp.read(entry)
            elif entry in available:
                bif = z.read(entry)
            else:
                print("missing bif", entry, file=sys.stderr)
                continue
            bsig, bver, n_files, n_tis, off_files = struct.unpack_from("<4s4sIII", bif, 0)
            index = {}
            for j in range(n_files):
                loc, off, size, t, _ = struct.unpack_from("<IIIHH", bif, off_files + j * 16)
                index[loc & 0x3FFF] = (off, size)
            for name, idx in items:
                if idx not in index:
                    continue
                off, size = index[idx]
                blob = bif[off:off + size]
                if len(blob) < 0x72 or not blob.startswith(b"ITM "):
                    continue
                unid, ident = struct.unpack_from("<II", blob, 0x08)
                itype = struct.unpack_from("<H", blob, 0x1C)[0]
                flags = struct.unpack_from("<I", blob, 0x18)[0]
                stack = struct.unpack_from("<H", blob, 0x38)[0]

                def s(ref):
                    if ref == 0xFFFFFFFF or ref >= len(tlk):
                        return ""
                    return tlk[ref].decode("utf-8", "replace")

                rows.append((name, itype, flags, stack, s(ident) or s(unid)))
    rows.sort()
    for r in rows:
        print("\t".join(str(x) for x in r))
    print(len(rows), "items", file=sys.stderr)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "ru_RU")
