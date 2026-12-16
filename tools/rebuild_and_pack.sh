#!/usr/bin/env bash
set -euo pipefail
cd /c/dev/iwd-gold
BT=/c/Android/Sdk/build-tools/35.0.0
SZ="/c/Program Files/7-Zip/7z.exe"
APK=apk/IcewindDaleEE_2.6.6.13_gold.apk
ARC=IcewindDaleEE_2.6.6.13_gold.7z

py -3 -I tools/build_inner.py apk/o out/patch.5546.com.beamdog.icewinddale.obb orig/obb/main.5546.com.beamdog.icewinddale.obb
java tools/BuildApk.java orig/base.apk apk/unsigned.apk apk/o
rm -f apk/o apk/aligned.apk
"$BT/zipalign.exe" -P 16 -f 4 apk/unsigned.apk apk/aligned.apk
rm -f apk/unsigned.apk "$APK" "$APK.idsig"
"$BT/apksigner.bat" sign --ks apk/iwd-mod.jks --ks-key-alias iwdmod --ks-pass pass:iwdmod123 --key-pass pass:iwdmod123 --out "$APK" apk/aligned.apk
rm -f apk/aligned.apk
"$BT/apksigner.bat" verify -v "$APK" | grep -E "Verified using v[1234] |Number of signers"
java tools/VerifyApk.java "$APK"

size=$(stat -c%s "$APK")
vol=$(( (size + 16*1024*1024) / 2 + 1 ))
rm -f "$ARC".*
(cd apk && "$SZ" a -t7z -mx5 -mmt=on "-v${vol}b" "../$ARC" "$(basename "$APK")")
ls -l "$ARC".*
"$SZ" t "$ARC.001"
