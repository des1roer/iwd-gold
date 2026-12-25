#!/usr/bin/env bash
set -euo pipefail
serial=${1:-}

PKG=com.beamdog.pstee
OBB=${PSTEE_OBB:-/d/chrome/pstee-obb/main.916.$PKG.obb}
W=${PSTEE_WORK:-/d/chrome/pstee-work}
TOOLS=/c/dev/iwd-gold/tools
ADB=/c/Android/Sdk/platform-tools/adb.exe

mkdir -p "$W"
py -3 -I "$TOOLS/extract_res.py" "$(cygpath -m "$OBB")" "$(cygpath -m "$W")" UI.MENU > "$W/extract.log"
py -3 -I "$TOOLS/list_items.py" "$(cygpath -m "$OBB")" "$(cygpath -m "$OBB")" ru_RU > "$W/items.tsv"
py -3 -I "$TOOLS/bgee/patch_gold.py" "$W/UI.MENU"
py -3 -I "$TOOLS/patch_cheats.py" "$W/UI.MENU" "$W/items.tsv" pstee

if [ -n "$serial" ]; then
    remote=/sdcard/Android/data/$PKG/files/override
    export MSYS_NO_PATHCONV=1
    "$ADB" -s "$serial" shell am force-stop "$PKG"
    "$ADB" -s "$serial" shell mkdir -p "$remote"
    "$ADB" -s "$serial" push "$(cygpath -m "$W/UI.MENU")" "$remote/UI.MENU"
    "$ADB" -s "$serial" shell ls -l "$remote"
fi
