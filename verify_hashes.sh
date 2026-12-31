#!/usr/bin/env bash
# 對晒呢三个檔案嘅 hash（來源见 SOURCES.md）。喺檔案所屬目錄行：bash verify_hashes.sh
set -u

# 官方 SHA256（ROM / addonsu）— 由 release page 嘅 SHA256SUMS.txt
check_sha() {
  local f="$1" want="$2"
  if [ ! -f "$f" ]; then echo "MISSING  $f"; return 1; fi
  local got; got=$(sha256sum "$f" | awk '{print $1}')
  if [ "$got" = "$want" ]; then echo "OK sha256 $f"; else echo "FAIL sha256 $f"; echo "   want $want"; echo "   got  $got"; return 1; fi
}
# 官方 MD5（TWRP img — AFH 顯示嗰個）
check_md5() {
  local f="$1" want="$2"
  if [ ! -f "$f" ]; then echo "MISSING  $f"; return 1; fi
  local got; got=$(md5sum "$f" | awk '{print $1}')
  if [ "$got" = "$want" ]; then echo "OK md5    $f"; else echo "FAIL md5   $f"; echo "   want $want"; echo "   got  $got"; return 1; fi
}

fail=0
check_sha lineage-15.1-santos10wifi-oreo-v2.8-xda.zip 9426b004d2eb81e02fabaad64bffffe33a921ffea2beac30aeb5c06611e25bef || fail=1
check_sha addonsu-15.1-x86-signed.zip                 bebc92b8f6b46403a1c54bcb40b53c9ff79607d42d89e59b42849a2c0661f1f1 || fail=1
check_md5 twrp-3.4.0-3-santos10wifi.img               81f5a4156a6a84d7308bb30a3a1d1d29 || fail=1

# 大細都要啱（ROM 509,536,750 / addonsu 1,138,776 / TWRP 10,485,760 bytes）
echo "--- sizes ---"
for f in lineage-15.1-santos10wifi-oreo-v2.8-xda.zip addonsu-15.1-x86-signed.zip twrp-3.4.0-3-santos10wifi.img; do
  [ -f "$f" ] && echo "$(stat -c%s "$f" 2>/dev/null || wc -c < "$f")  $f"
done

[ "$fail" = 0 ] && echo "ALL HASHES OK" || echo "AT LEAST ONE HASH MISMATCH - 唔好落機"
exit $fail
