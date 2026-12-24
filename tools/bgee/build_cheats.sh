#!/usr/bin/env bash
set -euo pipefail
game=$1
serial=${2:-}

case "$game" in
  bg1)
    pkg=com.beamdog.baldursgateenhancededition
    obb=patch.6036.$pkg.obb
    main_obb=main.6036.$pkg.obb
    victim=lang/de_DE/movies/blackpit.wbm
    src_apk="D:/chrome/[APK]_baldurs-gate-enhanced-edition_v.2.6.6.13_[androidapplications.store].apk"
    name=BaldursGateEE_2.6.6.13_gold
    entry=assets/obb/$obb
    ;;
  bg2)
    pkg=com.beamdog.baldursgateIIenhancededition
    obb=patch.5826.$pkg.obb
    main_obb=main.5826.$pkg.obb
    victim=lang/pl_PL/movies/MELISSAN.wbm
    src_apk="D:/chrome/[APK][Mod]_baldurs-gate-ii-enhanced-ed_v.2.6.6.13_[androidapplications.store]_2.apk"
    name=BaldursGateIIEE_2.6.6.13_gold
    entry=assets/$obb
    ;;
  *) echo "usage: $0 bg1|bg2 [adb-serial]" >&2; exit 2 ;;
esac

W=/d/bgmod
TOOLS=/c/dev/iwd-gold/tools
ADB=/c/Android/Sdk/platform-tools/adb.exe
menu=$W/out/UI.MENU.$game
items=$W/out/items.$game.tsv

cp "$W/$game/UI.MENU" "$menu"
py -3 -I "$TOOLS/list_items.py" "$W/$game/$main_obb" "$W/$game/$obb" ru_RU > "$items"
py -3 -I "$TOOLS/bgee/patch_gold.py" "$menu"
py -3 -I "$TOOLS/patch_cheats.py" "$menu" "$items" "$game"
py -3 -I "$TOOLS/bgee/build_patch_obb.py" "$W/$game/$obb" "$W/out/$obb" "$menu" "$victim"

if [ -n "$serial" ]; then
  remote=/sdcard/Android/obb/$pkg/$obb
  MSYS_NO_PATHCONV=1 "$ADB" -s "$serial" shell am force-stop "$pkg"
  MSYS_NO_PATHCONV=1 "$ADB" -s "$serial" push "$(cygpath -m "$W/out/$obb")" "$remote.new"
  MSYS_NO_PATHCONV=1 "$ADB" -s "$serial" shell mv "$remote.new" "$remote"
  MSYS_NO_PATHCONV=1 "$ADB" -s "$serial" shell ls -l "$remote"
fi

bash "$TOOLS/bgee/build_gold.sh" "$src_apk" "$entry" "$W/out/$obb" "$W/gold-$game" "$name"
