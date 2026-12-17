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

godbow = re.findall(
    r"\t\tarea\t\t(\d+) (\d+) (\d+) (\d+)\r?\n\t\tbam\t\t\t(\w+)\r?\n"
    r"\t\tsequence\t6\r?\n\t\ttext\t\t\t\"GODBOW_LABEL\"",
    data,
)
assert len(godbow) == 1, godbow
explore = re.findall(
    r"\t\tarea\t\t(\d+) \d+ \d+ \d+\r?\n(?:\t\t[^\r\n]*\r?\n)*?\t\ttext\t\t\t\"EXPLORE_LABEL\"",
    data,
)
assert len(explore) == 1, explore

gx, gy, gw, gh, bam = godbow[0]
gy, gh = int(gy), int(gh)
c1, c2, w = int(gx), int(explore[0]), int(gw)
h = gh if gh <= 34 else 40
step = h + 6 if gh <= 34 else h
rows = [gy - 4 * step + i * step for i in range(6)]
assert rows[0] >= 0, rows
c3 = c2 + w + 2


def button(x, y, w, h, label, action):
    return block([
        "button",
        "{",
        f"\tarea\t\t{x} {y} {w} {h}",
        f"\tbam\t\t\t{bam}",
        "\tsequence\t6",
        f"\ttext lua\t\"'{label}'\"",
        "\ttext style\t\"button\"",
        f"\taction\t\t\"{action}\"",
        "}",
    ], "\t")


def stat_button(y, label, stat):
    action = (
        "for i = 1, 6 do "
        f"C:Eval('ChangeStat(Player' .. i .. ',{stat},1,ADD)') end"
    )
    return button(c3, y, 100, h, label, action)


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
    button(c1, rows[0], w, h, "Сильн. лечение", "C:CreateItem('POTN52')")
    + button(c2, rows[0], w, h, "Закрыть", "Infinity_PopMenu('cheatConsole') cheatsOpen = 0")
    + button(c1, rows[1], w, h, "День", "C:SetHour(8)")
    + button(c2, rows[1], w, h, "Ночь", "C:SetHour(22)")
    + edit(c1, rows[2], c2 + w - c1, h, "cheatItemCode")
    + button(c1, rows[3], w, h, "Создать", create_item)
    + label(c2, rows[3], w, h, "КОД или КОД/кол-во")
    + "".join(
        stat_button(rows[i], f"{s} +1", s)
        for i, s in enumerate(("STR", "DEX", "CON", "INT", "WIS", "CHR"))
    )
)
data = menu_anchor.sub(lambda m: m.group(1) + extra, data)

gold_y = re.findall(
    r"\t\tarea\t\t\d+ (\d+) \d+ \d+\r?\n(?:\t\t[^\r\n]*\r?\n)*?\t\taction\t\t\"C:AddGold\(cheatGoldAmt\)\"",
    data,
)
assert len(gold_y) == 1, gold_y
gold_block = re.compile(
    r"\tbutton\r?\n\t\{\r?\n(?:\t\t[^\r\n]*\r?\n)*?"
    r"\t\taction\t\t\"C:AddGold\(cheatGoldAmt\)\"\r?\n\t\}\r?\n"
    r"\tedit\r?\n\t\{\r?\n(?:\t\t[^\r\n]*\r?\n)*?\t\tvar\t\tcheatGoldAmt\r?\n"
    r"(?:\t\t[^\r\n]*\r?\n)*?\t\}\r?\n"
)
assert len(gold_block.findall(data)) == 1
data = gold_block.sub("", data)

xp_area = re.compile(
    r"(\t\tarea\t\t\d+ )\d+( \d+ \d+\r?\n(?:\t\t[^\r\n]*\r?\n)*?"
    r"\t\t(?:action\t\t\"C:SetCurrentXP\(cheatXpAmt\)\"|var\t\tcheatXpAmt)\r?\n)"
)
assert len(xp_area.findall(data)) == 2
data = xp_area.sub(lambda m: m.group(1) + gold_y[0] + m.group(2), data)


def relabel(data, key, label):
    pattern = re.compile("\t\ttext\t\t\t\"" + key + "\"")
    assert len(pattern.findall(data)) == 1, key
    return pattern.sub(lambda m: f"\t\ttext lua\t\"'{label}'\"", data)


data = relabel(data, "GODBOW_LABEL", "Лук бога")
data = relabel(data, "EXPLORE_LABEL", "Открыть карту")

open(path, "wb").write(data.encode("utf-8"))
print("patched", bam, "cols", c1, c2, c3, "rows", rows, "h", h)
