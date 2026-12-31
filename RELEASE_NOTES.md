# GT-P5210 (Galaxy Tab 3 10.1 Wi-Fi) — LineageOS 15.1 Go / Android 8.1.0 鏡像 + 改機包

呢個 release  purposes 係 **archive**：原作者隨時可能 remove 檔 / 熄 thread，所以我原樣 mirror 低，
出處同授權見 repo 嘅 `NOTICE_MIRRORS.md` 同 `SOURCES.md`。所有檔案已對過 upstream hash，**唔準就唔好落機**。

## 呢度嘅檔案
| 檔案 | 大細 | SHA256 / MD5 | 嚟自 |
|---|---|---|---|
| `lineage-15.1-santos10wifi-oreo-v2.8-xda.zip` | 509,536,750 | SHA256 `9426b004d2eb81e02fabaad64bffffe33a921ffea2beac30aeb5c06611e25bef` | MahanYou（XDA / GitHub release v2.8） |
| `addonsu-15.1-x86-signed.zip` | 1,138,776 | SHA256 `bebc92b8f6b46403a1c54bcb40b53c9ff79607d42d89e59b42849a2c0661f1f1` | LineageOS su addon（x86） |
| `addonsu-remove-15.1-x86-signed.zip` | 942,555 | SHA256 `b5cef6ddbc2c1b8f84e04546a945e31b34dd6bf0b07936ea78a01cc226b0af77` | 同上（移除 root 用） |
| `twrp-3.4.0-3-santos10wifi.img` | 10,485,760 | MD5 `81f5a4156a6a84d7308bb30a3a1d1d29` | nels83 / santos10-dev port，dpdudek 上傳（AndroidFileHost） |

## 版本（我部機 flash 完實際行緊）
- Android **8.1.0**（API 27），build ID `OPM7.181205.001`，`userdebug` / `release-keys`
- ROM **LineageOS 15.1 Go — v2.8 (UNOFFICIAL)**，`ro.lineage.version = 15.1-UNOFFICIAL-santos10wifi`，ROM build date 2026-08-21
- Recovery **TWRP 3.4.0-3**；root = LineageOS su addon（`/system/xbin/su`）
- SELinux **Permissive**；`/data` = **f2fs**；WebView **100.0.4896.127**（唔准更新）
- 改機前：CM12.1（Android 5.1.1）、bootloader `P5210ZCUAND1`、官方 fingerprint `P5210XXUBOB1`
- 詳細全部寫喺 `VERSIONS.md`

## 落機順序（簡短；全文見 `GUIDE.md`）
```
Wipe → Format Data (type yes)  →  adb sideload ROM  →  reboot recovery
   →  twrp install addonsu  →  reboot  →  Settings → Developer options → Root access = Apps and ADB
```
萬一死機：`UNBRICK.md`（`dd` 返 TWRP／Odin 返官方 4.4.2／EFS 還原）。

## 覆核
```bash
bash verify_hashes.sh     # clone repo，再將上面嘅檔擺喺同一目錄
```
