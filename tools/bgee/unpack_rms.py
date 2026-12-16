import sys
import zlib

data = open(sys.argv[1], "rb").read()
out = sys.argv[2]
best = None
for i in range(len(data) - 2):
    if data[i] == 0x78 and data[i + 1] in (0x01, 0x5E, 0x9C, 0xDA):
        d = zlib.decompressobj()
        try:
            res = d.decompress(data[i:])
        except zlib.error:
            continue
        if len(res) > 1000:
            print(hex(i), len(res), d.eof)
            if best is None or len(res) > len(best):
                best = res
if best:
    open(out, "wb").write(best)
    print("written", len(best))
