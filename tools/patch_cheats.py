import re
import sys

path, items_path = sys.argv[1:3]
data = open(path, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in data else "\n"

C1, C2, C3 = 614, 760, 904
W1, W3 = 142, 100
H = 34
ROWS = [6, 46, 86, 126, 166, 206, 246]
LX, LW = 122, 484


def block(lines, indent):
    return "".join(indent + l + nl for l in lines)


def button(x, y, w, h, text, action):
    return block([
        "button",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        "\tbam\t\t\tGUIBUTNS",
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
    + item_list(LX, 34, LW, 180)
    + button(LX, 218, W1, H, "'Создать'", "cheatItemCreate()")
    + edit(LX + 148, 218, 60, H, "cheatItemQty")
    + label(LX + 214, 218, 270, H, "cheatItemStatus()")
    + button(LX, 256, W1, H, "'Закрыть'", "Infinity_PopMenu('cheatConsole') cheatsOpen = 0")
    + label(LX + 148, 256, 336, H, "'фильтр: часть названия или код'")
    + button(C1, ROWS[0], W1, H, "'Сильн. лечение'", "cheatItemGive('POTN52', 5)")
    + button(C2, ROWS[0], W1, H, "'Противоядие'", "cheatItemGive('POTN20', 5)")
    + button(C1, ROWS[1], W1, H, "'День'", "C:SetHour(8)")
    + button(C2, ROWS[1], W1, H, "'Ночь'", "C:SetHour(22)")
    + button(C1, ROWS[2], W1, H, "'Болты +2'", "cheatItemGive('BOLT06', 40)")
    + button(C2, ROWS[2], W1, H, "'Огн. болты'", "cheatItemGive('SEKOLAH', 40)")
    + button(C1, ROWS[3], W1, H, "'Стрелы +2'", "cheatItemGive('AROW11', 40)")
    + button(C2, ROWS[3], W1, H, "'Огн. стрелы +2'", "cheatItemGive('UAROW4A', 40)")
    + button(C1, ROWS[4], W1, H, "'Лук бога'", "C:CreateItem('godbow')")
    + button(C2, ROWS[4], W1, H, "'Открыть карту'", "C:ExploreArea()")
    + button(C1, ROWS[5], W1, H, "'Опыт'", "C:SetCurrentXP(cheatXpAmt)")
    + edit(C2, ROWS[5], W1, H, "cheatXpAmt")
    + button(C1, ROWS[6], W1, H, "'Снаряды +2'", "cheatItemGive('BULL03', 40)")
    + button(C2, ROWS[6], W1, H, "'Огн. снаряды +2'", "cheatItemGive('UBULL4A', 40)")
    + "".join(
        button(C3, ROWS[i], W3, H, f"'{s} +1'", stat_action(s))
        for i, s in enumerate(("STR", "DEX", "CON", "INT", "WIS", "CHR"))
    )
)

menu_block = re.compile(
    r"(menu\r?\n\{\r?\n\tname 'cheatMenu'\r?\n)(?:.*?)(\r?\n\}\r?\n)", re.S
)
assert len(menu_block.findall(data)) == 1
data = menu_block.sub(lambda m: m.group(1) + body.rstrip(nl) + m.group(2), data, count=1)

open(path, "wb").write(data.encode("utf-8"))
print("patched: items", len(items), "menu bytes", len(body))
