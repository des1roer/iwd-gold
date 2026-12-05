import re
import sys

path = sys.argv[1]
data = open(path, "rb").read()

pattern = re.compile(
    rb"(?P<i>[ \t]*)label(?P<nl>\r?\n)"
    rb"(?P<body>[ \t]*\{\r?\n[ \t]*area 390 474 118 24\r?\n"
    rb"[ \t]*text lua \"characters\[id\]\.gold\"\r?\n"
    rb"[ \t]*text style \"gold\"\r?\n"
    rb"(?P<ai>[ \t]*)text align center center\r?\n)"
)

matches = pattern.findall(data)
assert len(matches) == 1, len(matches)


def repl(m):
    nl = m.group("nl")
    return (
        m.group("i") + b"button" + nl + m.group("body")
        + m.group("ai") + b"action \"C:AddGold(10000) Infinity_UpdateLuaStats()\"" + nl
    )


open(path, "wb").write(pattern.sub(repl, data))
print("patched")
