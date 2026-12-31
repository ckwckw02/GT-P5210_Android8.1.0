# 出處 / 出處核對（SOURCES）

全部檔案我都對過 hash 先落機；以下連結同 hash 就係我用開嘅來源，方便你日後自己核。
日期：2026-12-30（UTC+8）。

## 1. ROM — LineageOS 15.1 Go (Android 8.1.0) for GT-P5210
| 項 | 內容 |
|---|---|
| 作者 | **MahanYou**（XDA member，帖係 2026-12-18 開） |
| XDA thread | https://xdaforums.com/t/rom-8-1-0-unofficial-gt-p5210-lineageos-15-1-go-for-galaxy-tab-3-10-1-wi-fi.4813457/ |
| Release page | https://github.com/ThePharaoh23/santos10wifi-oreo-releases/releases/tag/v2.8 |
| ROM 檔 | `lineage-15.1-santos10wifi-oreo-v2.8-xda.zip`（509,536,750 bytes）<br>https://github.com/ThePharaoh23/santos10wifi-oreo-releases/releases/download/v2.8/lineage-15.1-santos10wifi-oreo-v2.8-xda.zip |
| 官方 SHA256 | `9426b004d2eb81e02fabaad64bffffe33a921ffea2beac30aeb5c06611e25bef`（我落機前 `sha256sum` 對過，完全一致） |
| 官方 sums 檔 | https://github.com/ThePharaoh23/santos10wifi-oreo-releases/releases/download/v2.8/SHA256SUMS.txt |
| Changelog | https://github.com/ThePharaoh23/santos10wifi-oreo-releases/blob/main/CHANGELOG.md |
| Kernel 源碼 | https://github.com/ThePharaoh23/android_kernel_samsung_santos10/tree/Oreo-8.1 （branch `Oreo-8.1`, commit `8b43d8a6136`, Linux 3.4.113, GCC 12.3.0） |
| 佢 base 自邊度 | 作者 credits：Asus ZenFone 5 (T00F) LineageOS 15.1 x86 port — https://github.com/zenfone-x86/t00f_roms/releases/tag/15.1-20260821 ；同埋 santos10-dev、LineageOS team |
| License | 作者寫 GPLv2（見 XDA 帖「Version Information & Source」） |
| 要留意 | 呢個唔係 LineageOS 官方 build，係得 12 日歷史嘅 cross-device port；SELinux Permissive；IR blaster 唔 work；`recovery-from-boot.p` 有喺 `/system` |

## 2. Recovery — TWRP 3.4.0-3 (santos10wifi)
| 項 | 內容 |
|---|---|
| Port 作者 | **nels83**（santos10-dev team）— `[RECOVERY][GT-P52XX][UNOFFICIAL] TWRP 3.x` |
| XDA thread | https://xdaforums.com/t/recovery-gt-p52xx-unofficial-twrp-3-x-for-samsung-galaxy-tab-3-10-1.3340938/ （第 2 樓有分 model／分 Odin/zip/Heimdall 嘅連結） |
| Source | https://github.com/santos10-dev/android_device_samsung_santos10wifi/tree/twrp<br>https://github.com/santos10-dev/android_kernel_samsung_santos10/tree/twrp<br>https://github.com/santos10-dev/android_device_samsung_santos10-common/tree/twrp |
| 我實際落嘅檔案 | `twrp-3.4.0-3-santos10wifi.img`（10,485,760 bytes）— 上传者 **dpdudek**（AndroidFileHost）<br>https://androidfilehost.com/?fid=8889791610682909883 |
| AFH 列嘅官方 MD5 | `81f5a4156a6a84d7308bb30a3a1d1d29`（我落得嚟嘅檔案 `md5sum` 一致；`dd` 入分區之後又用 `count=1280` 覆讀同一段位，MD5 相同） |
| 點解唔係 twrp.me | twrp.me 冇收 Galaxy Tab 3 10.1（官方 device list 冇呢部），所以要由 XDA/AFH 搵 unofficial build |
| AFH 落檔方法 | 佢個連結係 JS 先至有：開 page → click `#loadMirror` → 會 POST `/libs/otf/mirrors.otf.php` 返 JSON，內有 `MIRRORS[].url`（一次性的 `https://<mirror>.androidfilehost.com/dl/<token>/<ts>/<fid>/file`），拿住條 url 用 curl 就得 |

## 3. Root — LineageOS 15.1 su addon（x86）
| 項 | 內容 |
|---|---|
| 檔 | `addonsu-15.1-x86-signed.zip`（1,138,776 bytes）— LineageOS 官方 root addon 嘅 x86 build，由 ROM 作者 repack 喺同一個 release page |
| 連結 | https://github.com/ThePharaoh23/santos10wifi-oreo-releases/releases/download/v2.8/addonsu-15.1-x86-signed.zip |
| 官方 SHA256 | `bebc92b8f6b46403a1c54bcb40b53c9ff79607d42d89e59b42849a2c0661f1f1`（已對） |
| 官方 MD5（author thread） | `84479f26b072826e9fcc120668caaae5`（push 到部機之後再 `md5sum` 一致） |
| Uninstaller | `addonsu-remove-15.1-x86-signed.zip`，SHA256 `b5cef6ddbc2c1b8f84e04546a945e31b34dd6bf0b07936ea78a01cc226b0af77` |
| LineageOS root 說明 | LineageOS changelog-21：root 開關已唔畀用 `adb shell` 改 — https://lineageos.org/Changelog-21/ （「Root access via ADB」段） |
| 設定位置 | `Settings → System → Developer options → Root access` → Disabled / Apps only / ADB only / Apps and ADB |

## 4. 工具
| 工具 | 出處 |
|---|---|
| adb / platform-tools | https://developer.android.com/tools/releases/platform-tools （我用 1.0.41） |
| Samsung USB driver（先至會認到 Download mode／MTP） | https://developer.samsung.com/mobile/android-usb-driver.html |
| Odin（萬一要用 Download mode 返官方 firmware 先使） | https://dl.kingroot.net/kingroot-windows/ODIN_3.14.1.zip 或 XDA 搵最新版本；本機未用，全部流程用 `dd` |
| 官方 4.4.2 firmware（unbrick 用） | SamFw / Frija：`P5210ZCUAND1`（bootloader）＋ `P5210XXUBOB1`（fingerprint），自己要同 country/csc 夾 |

## 5. 自己產生嘅檔案（唔含 big/sensitive，見 `.gitignore`）
| 檔 | 邊嚟 |
|---|---|
| `recovery_dump.bin` | dump 自改機前嘅 `RECOVERY`（舊 **TWRP 2.8.7.1**）— 你嘅 undo 路徑 |
| `efs_backup.bin` | 改機前 EFS dump，MD5 `de7d8f826b2eeecc3d1787ed869abb75` |
| `efs_backup_postLOS.bin` | 裝咗 LineageOS 之後 EFS dump，MD5 `ee6e1a2c1457337233fbbc13addf92ab`（EFS 會被系统寫 runtime state，改動係正常） |
| `twrp_2018_recovery.log` | 部機 2018-09-21 第一次行 TWRP 嘅 log（佐證：TWRP 2.8.7.1 由 2018 用到我哋升級之前） |
| `ramdump_recovery.img` | 解開舊 recovery ramdisk 抽出嘅 cpio（16,419,584 bytes）；TWRP 版號係從 `ro.twrp.version` 字串黎 |

> ⚠️ dump 檔冇放呢個 repo（`.gitignore` 已排除）：`EFS` 同 recovery dump 內含 Wi-Fi/BT calibration，
> 而 `ro.boot.serialno` 都唔喺呢度寫 — public repo 會外洩。要嘅人喺自己機 `adb devices -l` 自己攞。
