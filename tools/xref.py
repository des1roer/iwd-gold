import re
import sys

asm_path, target_hex = sys.argv[1], sys.argv[2]
target = int(target_hex, 16)
page, lo = target & ~0xFFF, target & 0xFFF
lines = open(asm_path, encoding="utf-8", errors="replace").read().splitlines()
adrp_re = re.compile(r"adrp\s+(x\d+), 0x%x$" % page)
for i, line in enumerate(lines):
    m = adrp_re.search(line)
    if not m:
        continue
    reg = m.group(1)
    for j in range(i + 1, min(i + 6, len(lines))):
        if re.search(r"add\s+x\d+, %s, #0x%x$" % (reg, lo), lines[j]):
            print("\n".join(lines[i:i + 16]))
            print("----")
            break
