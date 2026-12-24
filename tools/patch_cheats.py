import re
import sys

path, items_path = sys.argv[1:3]
preset = sys.argv[3] if len(sys.argv) > 3 else "iwd"
data = open(path, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in data else "\n"

PRESETS = {
    "iwd": {
        "heal": ("Сильн. лечение", "POTN52", 5),
        "antidote": ("Противоядие", "POTN20", 5),
        "ammo": [
            ("Огн. болты", "SEKOLAH", 80),
            ("Огн. стрелы +2", "UAROW4A", 80),
            ("Огн. снаряды +2", "UBULL4A", 80),
        ],
    },
    "bg1": {
        "heal": ("Улучш. лечение", "POTN52", 5),
        "antidote": ("Противоядие", "POTN20", 5),
        "ammo": [
            ("Болты молний", "BOLT03", 80),
            ("Огн. стрелы +2", "AROW08", 80),
            ("Огн. снаряды +1", "BULL07", 80),
        ],
    },
    "bg2": {
        "heal": ("Макс. исцеление", "POTN55", 5),
        "antidote": ("Противоядие", "POTN20", 5),
        "ammo": [
            ("Болты молний", "BOLT03", 80),
            ("Огн. стрелы", "AROW08", 80),
            ("Снаряды +4", "BULL06", 80),
        ],
    },
}
assert preset in PRESETS, preset
CHEATS = PRESETS[preset]

MENU_H = 298
LX, LW = 122, 484

menu_block = re.compile(
    r"(menu\r?\n\{\r?\n\tname 'cheatMenu'\r?\n)(.*?)(\r?\n\}\r?\n)", re.S
)
stock = menu_block.search(data)
assert stock, "cheatMenu not found"
stock_buttons = re.findall(
    r"area\s+(\d+) (\d+) (\d+) (\d+)\r?\n\s*bam\s+(\w+)", stock.group(2)
)
assert stock_buttons, "no stock cheat buttons"
W1, H = int(stock_buttons[0][2]), int(stock_buttons[0][3])
BAM = stock_buttons[0][4]
C1 = min(int(b[0]) for b in stock_buttons if int(b[0]) >= 500)
C2 = C1 + W1 + 4
C3 = C2 + W1 + 4
W3 = 100
STEP = H + 6
ROWS = [6 + i * STEP for i in range(10) if 6 + i * STEP + H <= MENU_H - 10]
assert len(ROWS) >= 6, ROWS
CLOSE_Y = MENU_H - 4 - H
CREATE_Y = CLOSE_Y - H - 4
LIST_H = CREATE_Y - 40
XP_ROW = 2 + (len(CHEATS["ammo"]) + 1) // 2
assert XP_ROW < len(ROWS), XP_ROW


def block(lines, indent):
    return "".join(indent + l + nl for l in lines)


def button(x, y, w, h, text, action):
    return block([
        "button",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        f"\tbam\t\t\t{BAM}",
        "\tsequence\t6",
        f"\ttext lua\t\"{text}\"",
        "\ttext style\t\"button\"",
        f"\taction\t\t\"{action}\"",
        "}",
    ], "\t")


def edit(x, y, w, h, var, action=None):
    lines = [
        "edit",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        f"\tvar\t\t{var}",
        "\ttext style\t\"edit\"",
        "\tfill\t\t112 111 111 64",
        "\tmaxlines\t1",
    ]
    if action:
        lines += ["\taction", "\t\"", f"\t\t{action}", "\t\"" ]
    lines.append("}")
    return block(lines, "\t")


def label(x, y, w, h, text, style="label"):
    return block([
        "label",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        f"\ttext lua\t\"{text}\"",
        f"\ttext style\t\"{style}\"",
        "\ttext align\tcenter center",
        "}",
    ], "\t")


def item_list(x, y, w, h):
    return block([
        "list",
        "{",
        "\tcolumn",
        "\t{",
        "\t\twidth 24",
        "\t\tlabel",
        "\t\t{",
        "\t\t\tarea 0 0 -1 -1",
        "\t\t\ttext lua \"cheatItemCell(rowNumber, 1)\"",
        "\t\t\ttext style \"list\"",
        "\t\t}",
        "\t}",
        "\tcolumn",
        "\t{",
        "\t\twidth 76",
        "\t\tlabel",
        "\t\t{",
        "\t\t\tarea 0 0 -1 -1",
        "\t\t\ttext lua \"cheatItemCell(rowNumber, 2)\"",
        "\t\t\ttext style \"list\"",
        "\t\t}",
        "\t}",
        f"\tarea\t\t{x} {y} {w} {h}",
        "\trowheight\t18",
        "\ttable\t\t\"cheatItemList\"",
        "\tvar\t\tcheatItemSel",
        "\tscrollbar\t'GUISCRC'",
        "}",
    ], "\t")


def give(entry):
    label_text, code, qty = entry
    return f"cheatItemGive('{code}', {qty})"


def stat_action(stat):
    return f"for i = 1, 6 do C:Eval('ChangeStat(Player' .. i .. ',{stat},1,ADD)') end"


def lua_quote(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def load_items():
    rows = []
    seen = set()
    for line in open(items_path, encoding="utf-8"):
        parts = line.rstrip("\n").split("\t")
        if len(parts) != 5:
            continue
        code, itype, flags, stack, name = parts
        name = name.strip()
        if not name or "NO TRANS" in name:
            continue
        if code in seen:
            continue
        seen.add(code)
        rows.append((code, name))
    rows.sort(key=lambda r: (r[1].lower(), r[0]))
    assert len(rows) > 500, len(rows)
    return rows


sidebar_anchor = re.compile(
    r"(\t\t\te:GetActiveEngine\(\):OnLeftPanelButtonClick\(8\)\r?\n\t\t\"\r?\n\t\}\r?\n)"
)
assert len(sidebar_anchor.findall(data)) == 1
cheat_toggle = block([
    "button",
    "{",
    "\tarea 3 454 73 55",
    "\tenabled \"not e:IsMultiplayer() and worldScreen == e:GetActiveEngine()\"",
    "\ttext lua \"'ЧИТЫ'\"",
    "\ttext style \"button\"",
    "\tclickable lua \"sidebarsGreyed ~= 1\"",
    "\taction",
    "\t\"",
    "\t\tif cheatsOpen == 1 then",
    "\t\t\tInfinity_PopMenu('cheatConsole')",
    "\t\t\tcheatsOpen = 0",
    "\t\telse",
    "\t\t\tInfinity_PushMenu('cheatConsole')",
    "\t\t\tcheatsOpen = 1",
    "\t\tend",
    "\t\"",
    "}",
], "\t")
data = sidebar_anchor.sub(lambda m: m.group(1) + cheat_toggle, data)

items = load_items()
item_rows = "".join(
    "\t{%s, %s, %s},%s" % (lua_quote(c), lua_quote(n), lua_quote((c + " " + n).lower()), nl)
    for c, n in items
)
lua = (
    "cheatItemFilter = ''" + nl
    + "cheatItemQty = 10" + nl
    + "cheatItemSel = 1" + nl
    + "cheatItemFilterLast = nil" + nl
    + "cheatItemsAll =" + nl
    + "{" + nl
    + item_rows
    + "}" + nl
    + "cheatItemList = cheatItemsAll" + nl
    + nl
    + "function cheatLower(s)" + nl
    + "\ts = string.lower(s)" + nl
    + "\ts = string.gsub(s, '\\208[\\144-\\159]', function(c) return '\\208' .. string.char(string.byte(c, 2) + 32) end)" + nl
    + "\ts = string.gsub(s, '\\208[\\160-\\175]', function(c) return '\\209' .. string.char(string.byte(c, 2) - 32) end)" + nl
    + "\ts = string.gsub(s, '\\208\\129', '\\209\\145')" + nl
    + "\treturn s" + nl
    + "end" + nl
    + nl
    + "function cheatItemsRefresh(force)" + nl
    + "\tlocal f = tostring(cheatItemFilter or '')" + nl
    + "\tif f == cheatItemFilterLast and not force then" + nl
    + "\t\treturn" + nl
    + "\tend" + nl
    + "\tcheatItemFilterLast = f" + nl
    + "\tcheatItemSel = 1" + nl
    + "\tlocal q = cheatLower(trim(f))" + nl
    + "\tif q == '' then" + nl
    + "\t\tcheatItemList = cheatItemsAll" + nl
    + "\t\treturn" + nl
    + "\tend" + nl
    + "\tlocal out = {}" + nl
    + "\tfor i = 1, #cheatItemsAll do" + nl
    + "\t\tlocal it = cheatItemsAll[i]" + nl
    + "\t\tif string.find(it[3], q, 1, true) then" + nl
    + "\t\t\ttable.insert(out, it)" + nl
    + "\t\tend" + nl
    + "\tend" + nl
    + "\tcheatItemList = out" + nl
    + "end" + nl
    + nl
    + "function cheatItemCell(row, col)" + nl
    + "\tlocal it = cheatItemList[row]" + nl
    + "\tif it == nil then" + nl
    + "\t\treturn ''" + nl
    + "\tend" + nl
    + "\treturn it[col]" + nl
    + "end" + nl
    + nl
    + "function cheatItemStatus()" + nl
    + "\tcheatItemsRefresh()" + nl
    + "\tlocal n = #cheatItemList" + nl
    + "\tif n == 0 then" + nl
    + "\t\treturn 'ничего не найдено'" + nl
    + "\tend" + nl
    + "\tlocal sel = cheatItemList[cheatItemSel]" + nl
    + "\tif sel == nil then" + nl
    + "\t\treturn n .. ' шт.'" + nl
    + "\tend" + nl
    + "\treturn sel[1] .. '  (' .. n .. ')'" + nl
    + "end" + nl
    + nl
    + "function cheatItemGive(code, qty)" + nl
    + "\tif code == nil or code == '' then" + nl
    + "\t\treturn" + nl
    + "\tend" + nl
    + "\tif qty == nil or qty < 1 then" + nl
    + "\t\tC:CreateItem(code)" + nl
    + "\telse" + nl
    + "\t\tC:CreateItem(code, qty)" + nl
    + "\tend" + nl
    + "end" + nl
    + nl
    + "function cheatItemCreate()" + nl
    + "\tcheatItemsRefresh()" + nl
    + "\tlocal qty = tonumber(cheatItemQty) or 1" + nl
    + "\tlocal s = trim(tostring(cheatItemFilter or ''))" + nl
    + "\tlocal m1, m2 = string.match(s, '^([^/,%s]+)[/,%s]+(%d+)$')" + nl
    + "\tif m1 ~= nil then" + nl
    + "\t\tcheatItemGive(m1, tonumber(m2))" + nl
    + "\t\treturn" + nl
    + "\tend" + nl
    + "\tlocal sel = cheatItemList[cheatItemSel]" + nl
    + "\tif sel ~= nil then" + nl
    + "\t\tcheatItemGive(sel[1], qty)" + nl
    + "\telseif s ~= '' then" + nl
    + "\t\tcheatItemGive(s, qty)" + nl
    + "\tend" + nl
    + "end" + nl
)

var_anchor = re.compile(r"(cheatGoldAmt = 1000000\r?\ncheatXpAmt = 500000\r?\n)")
assert len(var_anchor.findall(data)) == 1
data = var_anchor.sub(lambda m: m.group(1) + nl + lua, data)

body = (
    block(["ignoreEsc", ""], "\t")
    + block(["onOpen", "\"", "\tcheatItemsRefresh(1)", "\""], "\t")
    + nl
    + block([
        "label",
        "{",
        "\tarea 100 0 809 298",
        "\tmosaic 'GUWBTP30'",
        "}",
    ], "\t")
    + edit(LX, 6, LW, 24, "cheatItemFilter")
    + item_list(LX, 34, LW, LIST_H)
    + button(LX, CREATE_Y, W1, H, "'Создать'", "cheatItemCreate()")
    + edit(LX + W1 + 6, CREATE_Y, 60, H, "cheatItemQty")
    + label(LX + W1 + 72, CREATE_Y, LW - W1 - 72, H, "cheatItemStatus()")
    + button(LX, CLOSE_Y, W1, H, "'Закрыть'", "Infinity_PopMenu('cheatConsole') cheatsOpen = 0")
    + label(LX + W1 + 6, CLOSE_Y, LW - W1 - 6, H, "'фильтр: часть названия или код'")
    + button(C1, ROWS[0], W1, H, f"'{CHEATS['heal'][0]}'", give(CHEATS["heal"]))
    + button(C2, ROWS[0], W1, H, f"'{CHEATS['antidote'][0]}'", give(CHEATS["antidote"]))
    + button(C1, ROWS[1], W1, H, "'День'", "C:SetHour(8)")
    + button(C2, ROWS[1], W1, H, "'Ночь'", "C:SetHour(22)")
    + "".join(
        button(C1 if i % 2 == 0 else C2, ROWS[2 + i // 2], W1, H, f"'{a[0]}'", give(a))
        for i, a in enumerate(CHEATS["ammo"])
    )
    + button(C1, ROWS[XP_ROW], W1, H, "'Опыт'", "C:SetCurrentXP(cheatXpAmt)")
    + edit(C2, ROWS[XP_ROW], W1, H, "cheatXpAmt")
    + "".join(
        button(C3, ROWS[i], W3, H, f"'{s} +1'", stat_action(s))
        for i, s in enumerate(("STR", "DEX", "CON", "INT", "WIS", "CHR"))
    )
)

assert len(menu_block.findall(data)) == 1
data = menu_block.sub(lambda m: m.group(1) + body.rstrip(nl) + m.group(3), data, count=1)

open(path, "wb").write(data.encode("utf-8"))
print("patched: items", len(items), "menu bytes", len(body))
