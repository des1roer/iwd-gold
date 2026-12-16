#!/usr/bin/env bash
set -euo pipefail
SRC="D:/chrome/[APK][Mod]_baldurs-gate-ii-enhanced-ed_v.2.6.6.13_[androidapplications.store]_2.apk"
OUT=/d/chrome/bg2ee_release
NAME=BaldursGateIIEE_2.6.6.13.apk
ARC=BaldursGateIIEE_2.6.6.13.7z
SZ="/c/Program Files/7-Zip/7z.exe"

mkdir -p "$OUT"
cd "$OUT"
rm -f "$NAME" "$ARC".*
cmd //c mklink //H "D:\\chrome\\bg2ee_release\\$NAME" "${SRC//\//\\}"
size=$(stat -c%s "$NAME")
vol=$(( size / 2 + 16*1024*1024 ))
"$SZ" a -t7z -mx5 -mmt=on "-v${vol}b" "$ARC" "$NAME"
rm -f "$NAME"
ls -l "$ARC".*
"$SZ" t "$ARC.001"
