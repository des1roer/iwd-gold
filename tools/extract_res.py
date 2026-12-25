import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obbzip import open_archive

RES_TYPES = {0x408: "MENU", 0x409: "LUA", 0x3f4: "2DA", 0x3f0: "IDS"}


def main(obb_path, wanted, out_dir):
    wanted = {w.upper() for w in wanted}
    z = open_archive(obb_path)
    if True:
        key = z.read("chitin.key")
        sig, ver, n_bif, n_res, off_bif, off_res = struct.unpack_from("<4s4sIIII", key, 0)
        bifs = []
        for i in range(n_bif):
            length, name_off, name_len, loc = struct.unpack_from("<IIHH", key, off_bif + i * 12)
            bifs.append(key[name_off:name_off + name_len].rstrip(b"\0").decode())
        found = []
        for i in range(n_res):
            name, rtype, locator = struct.unpack_from("<8sHI", key, off_res + i * 14)
            name = name.rstrip(b"\0").decode("latin1").upper()
            if rtype not in RES_TYPES:
                continue
            full = f"{name}.{RES_TYPES[rtype]}"
            if wanted and full not in wanted:
                print("available:", full, bifs[locator >> 20])
                continue
            found.append((full, bifs[locator >> 20], locator & 0x3FFF))
        for full, bif_name, idx in found:
            bif = z.read(bif_name.replace("\\", "/"))
            bsig, bver, n_files, n_tis, off_files = struct.unpack_from("<4s4sIII", bif, 0)
            for j in range(n_files):
                loc, off, size, t, _ = struct.unpack_from("<IIIHH", bif, off_files + j * 16)
                if (loc & 0x3FFF) == idx:
                    with open(f"{out_dir}/{full}", "wb") as f:
                        f.write(bif[off:off + size])
                    print("extracted", full, "from", bif_name, size, "bytes")
                    break


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[3:], sys.argv[2])
