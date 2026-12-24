#!/usr/bin/env bash
set -uo pipefail
cd /c/dev/iwd-gold
ADB=/c/Android/Sdk/platform-tools/adb.exe
SERIAL=${1:-19279312}
PKG=com.beamdog.icewinddale
SRC="out/patch.5546.$PKG.obb"
DST="/sdcard/Android/obb/$PKG/patch.5546.$PKG.obb"
export MSYS_NO_PATHCONV=1

run() {
    local tries=${TRIES:-5}
    local i rc
    for ((i = 1; i <= tries; i++)); do
        "$ADB" -s "$SERIAL" wait-for-device
        "$ADB" -s "$SERIAL" "$@"
        rc=$?
        if [ $rc -eq 0 ]; then
            return 0
        fi
        echo "retry $i/$tries: adb $* -> $rc" >&2
        sleep 3
    done
    return $rc
}

run shell svc power stayon usb
run shell am force-stop "$PKG"
TRIES=3 run push "$SRC" "$DST.new" || exit 1
run shell mv "$DST.new" "$DST" || exit 1
run shell ls -l "/sdcard/Android/obb/$PKG/"
