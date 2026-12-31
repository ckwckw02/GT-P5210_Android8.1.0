# GT-P5210 (Galaxy Tab 3 10.1 Wi-Fi) — TWRP 3.4.0-3 + LineageOS 15.1 Go (Android 8.1)

Repo：<https://github.com/ckwckw02/GT-P5210_Android8.1.0>
Release（ROM / root 包 / TWRP 鏡像）：<https://github.com/ckwckw02/GT-P5210_Android8.1.0/releases/tag/gt-p5210-lineage15.1-go-v2.8>
GitHub 對每個 release asset 都儲低咗 SHA256 digest，我哋已覆核佢哋同 upstream 官方 hash **完全一致**。

實測重現筆記。所有命令都係 2026-12-30/31 喺一部真實 GT-P5210 上做過並覆核輸出，唔係抄嚟嘅教學。
Device: **GT-P5210 (Wi-Fi only, codename `santos10wifi`, Intel Clovertrail+ x86, 1 GB RAM)**

> ⚠️ 呢個係 **unofficial / 個人 port** 嘅 ROM，SELinux 行 Permissive。改機自己負責；
> 文內每份檔案都有列明出處同官方 hash，落機之前請自己對 hash。

## 讀邊度
| 檔案 | 內容 |
|---|---|
| [`VERSIONS.md`](VERSIONS.md) | **實際版本記錄**：Android 8.1.0 / API 27 / build ID / ROM 版 / TWRP 版 / kernel / WebView 版 / 改機前狀態 / 分區 map |
| [`GUIDE.md`](GUIDE.md) | 全流程（讀機 → 驗證下載 → 升級 recovery → 真正 clean flash → root → 覆核），逐條 command |
| [`SOURCES.md`](SOURCES.md) | **出處**：所有下載連結、作者、日期、官方 SHA256/MD5、點解揀呢啲 |
| [`NOTICE_MIRRORS.md`](NOTICE_MIRRORS.md) | 呢度 mirror 咗邊啲 binary、邊個原作者、license、點覆核 |
| [`UNBRICK.md`](UNBRICK.md) | 死咗點算：`dd` 返 TWRP、返官方 4.4.2、EFS 還原 |
| [`verify_hashes.sh`](verify_hashes.sh) | 落咗檔案之後一個腳本對晒 hash |
| `MANIFEST.sha256` | 我哋做完之後實際持有檔案嘅 hash（唔包大檔，見 `.gitignore`） |

## 檔案喺邊度（ROM / TWRP mirror 位置）
| 檔案 | 位置 | 大細 |
|---|---|---|
| `lineage-15.1-santos10wifi-oreo-v2.8-xda.zip` | 呢個 repo 嘅 **Release**（509 MB > GitHub 100 MB per-file 上限，so 入唔到 branch） | 509,536,750 |
| `twrp-3.4.0-3-santos10wifi.img` | git branch（root 目錄）— 原樣 mirror | 10,485,760 |
| `addonsu-15.1-x86-signed.zip` / `addonsu-remove-…` | git branch（root 目錄）— 原樣 mirror | 1,138,776 / 942,555 |
```bash
# clone 完之後一次過對 hash（ROM 由 Release 落返同一個檔，擺喺同一目錄）
bash verify_hashes.sh
```

## 快速結論（如果只係想抄結果）
```
Final state:  Android 8.1.0 / lineage-15.1-UNOFFICIAL-santos10wifi / TWRP 3.4.0-3 / addonsu root
Verified by:  sys.boot_completed=1, ro.build.version.release=8.1.0,
              mount -> /data type f2fs, su -c id -> uid=0(root) context=u:r:sudaemon:s0
Recovery MD5: 81f5a4156a6a84d7308bb30a3a1d1d29 (first 10 MB of the RECOVERY partition)
```

## 踩過嘅兩課（最重要）
1. **`twrp wipe data` ≠ clean flash.** TWRP CLI 做嘅係 `Wiping data without wiping /data/media`；
   GUI `Wipe → Dalvik/Cache` 都唔夠。咁樣 installer 當成 *dirty* flash，保留舊 `/data`（仲係 ext4），
   結果係**永遠停喺開機畫面**，USB 完全唔 enumerate。真正 clean flash 要
   `Wipe → Format Data`（type `yes`），installer log 會見到 `[5/5] Formatting /data (F2FS)... OK`。
2. **ROM flash 會 format `/system`，之前 flash 咗嘅 root addon 會被清走。** 順序必須：ROM → 再 root 包。
   覆核：`ls -l /system/xbin/su`。

## 之後要記住嘅限制
- **Android System WebView 唔好更新過 `100.0.4896.127`**（SGX544MP2 GPU 會撗）。呢個 ROM 無 GApps，
  所以唔會自己update；手動裝野先會中。
- GApps-free：要 Play 就自己揀 microG / Aurora Store。924 MB RAM，唔好裝 heavy GApps。
- IR blaster 唔 work（作者已列出）。
- root 開關喺 `Settings → System → Developer options → Root access`（LineageOS 唔畀用 `adb shell` 改，一定要喺 device 擰）。
  想銀行 app 過到 root 偵測，就保留 `Disabled`，或者改用 Magisk。

## 出處（完整清單見 SOURCES.md）
- ROM：MahanYou — XDA thread（2026-12-18）+ GitHub `ThePharaoh23/santos10wifi-oreo-releases` v2.8
- TWRP 3.4.0-3：dpdudek（AndroidFileHost）／nels83 嘅 santos10-dev port
- addonsu：LineageOS 15.1 su addon（x86），由 ROM 作者一併 repack
