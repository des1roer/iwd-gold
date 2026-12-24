#!/usr/bin/env bash
set -euo pipefail
cd /c/dev/iwd-gold
cp work/res/UI.MENU mod/override/UI.MENU
py -3 -I tools/list_items.py orig/obb/main.5546.com.beamdog.icewinddale.obb orig/obb/patch.5546.com.beamdog.icewinddale.obb ru_RU > work/items_ru.tsv
py -3 -I tools/patch_menu.py mod/override/UI.MENU
py -3 -I tools/patch_cheats.py mod/override/UI.MENU work/items_ru.tsv
py -3 -I tools/build_obb.py orig/obb/patch.5546.com.beamdog.icewinddale.obb out/patch.5546.com.beamdog.icewinddale.obb mod/override/UI.MENU
bash tools/rebuild_and_pack.sh
