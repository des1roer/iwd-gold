import struct
import zlib

EOCD = b"PK\x05\x06"
CD_ENTRY = b"PK\x01\x02"


class ObbZip:
    def __init__(self, path):
        self.f = open(path, "rb")
        self.f.seek(0, 2)
        size = self.f.tell()
        tail_len = min(size, 1 << 16)
        self.f.seek(size - tail_len)
        tail = self.f.read(tail_len)
        pos = tail.rfind(EOCD)
        assert pos >= 0, "no end of central directory"
        cd_size, cd_off = struct.unpack_from("<II", tail, pos + 12)
        self.f.seek(cd_off)
        cd = self.f.read(cd_size)
        self.entries = {}
        off = 0
        while off + 46 <= len(cd) and cd[off:off + 4] == CD_ENTRY:
            (comp, _t, _d, _crc, csize, usize, nlen, elen, clen) = struct.unpack_from(
                "<H2H I 2I 3H", cd, off + 10
            )
            name = cd[off + 46:off + 46 + nlen].decode("utf-8", "replace")
            header = struct.unpack_from("<I", cd, off + 42)[0]
            self.entries[name] = (header, comp, csize, usize)
            off += 46 + nlen + elen + clen

    def namelist(self):
        return list(self.entries)

    def read(self, name):
        header, comp, csize, usize = self.entries[name]
        self.f.seek(header)
        sig, _v, _flag, _comp, _t, _d, _crc, _cs, _us, nlen, elen = struct.unpack(
            "<4s5H3I2H", self.f.read(30)
        )
        assert sig == b"PK\x03\x04", (name, sig)
        self.f.seek(header + 30 + nlen + elen)
        data = self.f.read(csize)
        if comp == 0:
            return data
        if comp == 8:
            return zlib.decompress(data, -15)
        raise ValueError(f"unsupported compression {comp} for {name}")

    def close(self):
        self.f.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


def open_archive(path):
    import zipfile
    try:
        z = zipfile.ZipFile(path)
        z.namelist()
        return z
    except Exception:
        return ObbZip(path)
