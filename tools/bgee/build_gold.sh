#!/usr/bin/env bash
set -euo pipefail
src_apk=$1
obb_entry=$2
patched_obb=$3
out_dir=$4
name=$5

BT=/c/Android/Sdk/build-tools/35.0.0
SZ="/c/Program Files/7-Zip/7z.exe"
KS=/c/dev/iwd-gold/apk/iwd-mod.jks
TOOLS=/c/dev/iwd-gold/tools/bgee

mkdir -p "$out_dir"
cd "$out_dir"
rm -f unsigned.apk aligned.apk "$name.apk" "$name.apk.idsig" "$name.7z".*

py -3 -I "$TOOLS/replace_obb.py" "$src_apk" unsigned.apk "$obb_entry" "$patched_obb"
"$BT/zipalign.exe" -P 16 -f 4 unsigned.apk aligned.apk
rm -f unsigned.apk
"$BT/apksigner.bat" sign --ks "$KS" --ks-key-alias iwdmod --ks-pass pass:iwdmod123 --key-pass pass:iwdmod123 --out "$name.apk" aligned.apk
rm -f aligned.apk "$name.apk.idsig"
"$BT/apksigner.bat" verify -v "$name.apk" | grep -E "Verified using v[1234] |Number of signers"

size=$(stat -c%s "$name.apk")
vol=$(( size / 2 + 16 * 1024 * 1024 ))
"$SZ" a -t7z -mx5 -mmt=on "-v${vol}b" "$name.7z" "$name.apk"
"$SZ" t "$name.7z.001"
ls -l "$name".*
