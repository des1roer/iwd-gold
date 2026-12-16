#!/usr/bin/env bash
set -euo pipefail
SRC=/c/Users/des/Downloads/bgee_apks
OUT=/c/Users/des/Downloads/bgee_out
BT=/c/Android/Sdk/build-tools/35.0.0
KS=/c/dev/iwd-gold/apk/iwd-mod.jks
TOOLS=/c/dev/iwd-gold/tools/bgee

mkdir -p "$OUT"
py -3 -I "$TOOLS/repack_apk.py" "$SRC/base.apk" "$OUT/base.unsigned.apk" 33 --keep-sig
py -3 -I "$TOOLS/repack_apk.py" "$SRC/split_FromRussiaWithLove.apk" "$OUT/split.unsigned.apk" - --keep-sig

for n in base split; do
  rm -f "$OUT/$n.aligned.apk" "$OUT/$n.apk" "$OUT/$n.apk.idsig"
  "$BT/zipalign.exe" -P 16 -f 4 "$OUT/$n.unsigned.apk" "$OUT/$n.aligned.apk"
  rm -f "$OUT/$n.unsigned.apk"
  "$BT/apksigner.bat" sign --v1-signing-enabled false --v2-signing-enabled true --v3-signing-enabled true --ks "$KS" --ks-key-alias iwdmod --ks-pass pass:iwdmod123 --key-pass pass:iwdmod123 --out "$OUT/$n.apk" "$OUT/$n.aligned.apk"
  rm -f "$OUT/$n.aligned.apk"
  "$BT/apksigner.bat" verify -v "$OUT/$n.apk" | grep -E "Verified using v[23] "
done
"$BT/aapt2.exe" dump badging "$OUT/base.apk" | grep -E "^package|targetSdkVersion"
ls -l "$OUT"
