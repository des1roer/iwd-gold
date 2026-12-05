import re
import sys

asm_path, so_path, start_hex, end_hex = sys.argv[1:5]
start, end = int(start_hex, 16), int(end_hex, 16)
data = open(so_path, "rb").read()


def cstr(a):
    e = data.index(b"\0", a)
    return data[a:e].decode("latin1")


page = {}
args = {}
for line in open(asm_path, encoding="utf-8", errors="replace"):
    m = re.match(r"\s+([0-9a-f]+):\s+(.*)", line)
    if not m:
        continue
    addr = int(m.group(1), 16)
    if addr < start or addr > end:
        continue
    ins = m.group(2)
    mm = re.match(r"adrp\s+(x\d+), 0x([0-9a-f]+)", ins)
    if mm:
        page[mm.group(1)] = int(mm.group(2), 16)
        continue
    mm = re.match(r"add\s+(x\d+), (x\d+), #0x([0-9a-f]+)$", ins)
    if mm and mm.group(2) in page:
        args[mm.group(1)] = page[mm.group(2)] + int(mm.group(3), 16)
        continue
    mm = re.match(r"bl\s+0x[0-9a-f]+ <(tolua_\w+)@plt>", ins)
    if mm:
        fn = mm.group(1)
        x1 = args.get("x1")
        name = cstr(x1) if x1 is not None and x1 < len(data) else "?"
        extra = ""
        if fn == "tolua_cclass" and "x2" in args:
            extra = " base=" + cstr(args["x2"]) + " super=" + cstr(args.get("x3", args["x2"]))
        print(hex(addr), fn, name, extra)
        args = {}
