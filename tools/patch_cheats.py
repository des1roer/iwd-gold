import re
import sys

path = sys.argv[1]
data = open(path, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in data else "\n"


def block(lines, indent):
    return "".join(indent + l + nl for l in lines)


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

item_var_anchor = re.compile(r"(cheatGoldAmt = 1000000\r?\ncheatXpAmt = 500000\r?\n)")
assert len(item_var_anchor.findall(data)) == 1
data = item_var_anchor.sub(
    lambda m: m.group(1) + "cheatItemCode = 'AROW08/20'" + nl, data
)

menu_anchor = re.compile(
    r"(\t\ttext\t\t\t\"EXPLORE_LABEL\"\r?\n\t\ttext style\t\"button\"\r?\n"
    r"\t\taction\t\t\"C:ExploreArea\(\)\"\r?\n\t\}\r?\n)"
)
assert len(menu_anchor.findall(data)) == 1


def button(x, y, w, h, label, action):
    return block([
        "button",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        "\tbam\t\t\tGUIBUTNS",
        "\tsequence\t6",
        f"\ttext lua\t\"'{label}'\"",
        "\ttext style\t\"button\"",
        f"\taction\t\t\"{action}\"",
        "}",
    ], "\t")


def stat_button(x, y, w, label, stat):
    action = (
        "for i = 1, 6 do "
        f"C:Eval('ChangeStat(Player' .. i .. ',{stat},1,ADD)') end"
    )
    return button(x, y, w, 34, label, action)


def edit(x, y, w, h, var):
    return block([
        "edit",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        f"\tvar\t\t{var}",
        "\ttext style\t\"edit\"",
        "\tfill\t\t112 111 111 64",
        "\tmaxlines\t1",
        "}",
    ], "\t")


def label(x, y, w, h, text):
    return block([
        "label",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        f"\ttext lua\t\"'{text}'\"",
        "\ttext style\t\"label\"",
        "\ttext align\tcenter center",
        "}",
    ], "\t")


create_item = (
    "local s = trim(tostring(cheatItemCode or '')) "
    "local code, qty = s:match('^([^/,%s]+)[/,%s]+(%d+)$') "
    "if code then C:CreateItem(code, tonumber(qty)) elseif s ~= '' then C:CreateItem(s) end"
)

extra = (
    button(614, 6, 142, 34, "Сильн. лечение", "C:CreateItem('POTN52')")
    + button(760, 6, 142, 34, "Закрыть", "Infinity_PopMenu('cheatConsole') cheatsOpen = 0")
    + button(614, 46, 142, 34, "День", "C:SetHour(8)")
    + button(760, 46, 142, 34, "Ночь", "C:SetHour(22)")
    + edit(614, 86, 288, 34, "cheatItemCode")
    + button(614, 126, 142, 34, "Создать", create_item)
    + label(760, 126, 142, 34, "КОД или КОД/кол-во")
    + stat_button(904, 6, 100, "STR +1", "STR")
    + stat_button(904, 46, 100, "DEX +1", "DEX")
    + stat_button(904, 86, 100, "CON +1", "CON")
    + stat_button(904, 126, 100, "INT +1", "INT")
    + stat_button(904, 166, 100, "WIS +1", "WIS")
    + stat_button(904, 206, 100, "CHR +1", "CHR")
)
data = menu_anchor.sub(lambda m: m.group(1) + extra, data)

gold_block = re.compile(
    r"\tbutton\r?\n\t\{\r?\n\t\tarea\t\t614 206 142 34\r?\n(?:\t\t[^\r\n]*\r?\n)*?"
    r"\t\taction\t\t\"C:AddGold\(cheatGoldAmt\)\"\r?\n\t\}\r?\n"
    r"\tedit\r?\n\t\{\r?\n\t\tarea\t\t760 206 142 34\r?\n\t\tvar\t\tcheatGoldAmt\r?\n"
    r"(?:\t\t[^\r\n]*\r?\n)*?\t\}\r?\n"
)
assert len(gold_block.findall(data)) == 1
data = gold_block.sub("", data)
for x in (614, 760):
    old = f"\t\tarea\t\t{x} 246 142 34"
    assert data.count(old) == 1, old
    data = data.replace(old, f"\t\tarea\t\t{x} 206 142 34")


def relabel(data, key, label):
    pattern = re.compile("\t\ttext\t\t\t\"" + key + "\"")
    assert len(pattern.findall(data)) == 1, key
    return pattern.sub(lambda m: f"\t\ttext lua\t\"'{label}'\"", data)


data = relabel(data, "GODBOW_LABEL", "Лук бога")
data = relabel(data, "EXPLORE_LABEL", "Открыть карту")

open(path, "wb").write(data.encode("utf-8"))
print("patched")
