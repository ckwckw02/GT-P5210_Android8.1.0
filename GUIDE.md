# 全流程（逐條 command，實測於 GT-P5210 / Windows 11 / platform-tools adb 1.0.41）

先講清楚：**呢個 procedure 會 wipe `/data`，改機自己負責**。
`ro.boot.emmc_checksum=3`（已 Custom flag）係改機之後嘅正常結果，唔可逆。

---

## 0. 睇清部機係乜（一定要先做，因為檔案分型號）
```bash
adb devices -l
adb shell getprop | grep -iE "product\.|build\.|boot|abi"
adb shell df /data /system
adb shell "cat /proc/partitions"
adb shell ls -l /dev/block/pci/*/*/*/by-name/        # Samsung x86/Clovertrail 先有呢條 path
```
重點睇：
| prop | 點解重要 |
|---|---|
| `ro.product.model` / `ro.product.device` | `GT-P5210` / `santos10wifi`；P5200=`santos103g`、P5220=`santos10lte`，**檔案唔通用** |
| `ro.build.display.id` + `ro.build.tags` | `userdebug` + `test-keys` = 已經有人改過機（我哋呢部原本係 CM12.1）→ **千祈唔好再落 stock root 包**（CF-Auto-Root 嗰類會蓋走 recovery 搞到 boot loop） |
| `ro.boot.emmc_checksum` | `3` = 已 flagged Custom |
| `ro.boot.bootloader` | 日後要返 firmware 嘅依據（我哋呢部 `P5210ZCUAND1`） |
| `ro.product.cpu.abi` | `x86` + `armeabi-v7a`（Houdini 翻譯）→ ARM app 會有部分 crash |

分區 map（`/proc/partitions` + by-name 覆核）：
```
RECOVERY=mmcblk0p11 (20M)   BOOT=mmcblk0p10 (20M)   EFS=mmcblk0p2 (20M)
SYSTEM=mmcblk0p8 (2.4G)     CACHE=mmcblk0p6 (350M)  USERDATA=mmcblk0p9 (11.8G)
```

## 1. Root（如果部機已經有 custom ROM，su 通常已喺 system 內建）
```bash
adb shell ls -l /system/bin/su /system/xbin/su      # 有 = 已內建 su
# 部機擰：Settings → Developer options → Root access → ADB & apps（CM/LineageOS 都要擰先用到）
adb root && adb shell id                            # 要見到 uid=0(root)
```
> `adb root` 之後 adbd 重啟，之後所有 `adb shell` 可能會無輸出拖到 timeout。
> 復原：`adb kill-server; sleep 2; adb wait-for-device`。唔好再 `adb root` 二次。

部機完全冇 custom ROM 先需要考虑 CF-Auto-Root（Chainfire，已 DEPRECATED，只支援官方 4.4.2 firmware）。

## 2. 落檔案 + 對 hash（唔好慳呢步）
跟 [`SOURCES.md`](SOURCES.md) 嘅連結落，然後：
```bash
bash verify_hashes.sh
```
要見到 ROM `9426b004d2eb81e02fabaad64bffffe33a921ffea2beac30aeb5c06611e25bef`、
addonsu SHA256 `bebc92b8f6b46403a1c54bcb40b53c9ff79607d42d89e59b42849a2c0661f1f1`、
TWRP MD5 `81f5a4156a6a84d7308bb30a3a1d1d29` 全部 match。

## 3. 升級 TWRP（Samsung 冇 fastboot，用 root `dd` 最快，唔使 Download mode/Odin）
```bash
# 备份而家個 recovery（呢個係你嘅 undo 路徑，一定要做）
adb shell "su -c 'dd if=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/RECOVERY of=/data/local/rec_dump.bin bs=8192'"
adb pull /data/local/rec_dump.bin C:/somewhere/recovery_dump.bin
# 順手 EFS 也 dump（Wi-Fi only 冇 IMEI，但有 Wi-Fi/BT calibration）
adb shell "su -c 'dd if=/dev/block/pci/.../by-name/EFS of=/data/local/efs_dump.bin bs=8192'"
adb pull /data/local/efs_dump.bin C:/somewhere/efs_dump.bin

adb push C:/somewhere/twrp-3.4.0-3-santos10wifi.img /data/local/twrp_new.img
adb shell "su -c 'dd if=/data/local/twrp_new.img of=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/RECOVERY bs=8192; sync'"
```
**覆核方法要注意**：分區 20 MB、image 10 MB，所以成個分區嘅 md5 永遠唔會 equal image md5。要咁覆：
```bash
adb shell "su -c 'dd if=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/RECOVERY of=/data/local/chk.img bs=8192 count=1280; md5sum /data/local/chk.img'"
# 應該 = 81f5a4156a6a84d7308bb30a3a1d1d29
```
點解 `.img` 可以直接 `dd`：佢本身就係 `ANDROID!` boot image，同分區入面既格式一致（`page_size=2048`, `hdr=0`），
而且 10,240 KB ≤ 20,480 KB 分區。想檢查可以用任何 boot-image parser（見 `scripts/`）。

## 4. 真正 clean flash LineageOS（呢步先係成件事嘅關鍵）
部機擰：**`Wipe → Format Data` → type `yes`**（唔係 Dalvik/Cache，唔係 `twrp wipe data`，見 README 嘅「踩過嘅兩課」）。
跟住 `Advanced → ADB Sideload`（唔好剔 Reboot after sideload）→ Swipe to Sideload。
PC：
```bash
adb devices -l                    # 要見到 state = sideload
adb sideload lineage-15.1-santos10wifi-oreo-v2.8-xda.zip    # ~5 分鐘
```
覆核 installer 有冇真係 clean（一定要睇 log，唔好淨係睺「Install complete」）：
```bash
adb shell "tail -40 /tmp/recovery.log" | grep -E "Formatting|complete|RC="
# 期望：[5/5] Formatting /data (F2FS)... OK / Installation complete. Reboot system.
#        I:Updater process ended with RC=0
adb shell "mount | grep ' /data '"    # 應該 type=f2fs，df 得百幾 MB used
adb reboot
```
> ROM zip 千祈唔好擺 `/data`（format 會冇咗）亦唔好擺 `/tmp`（細過晒）。無 SD 卡/OTG 就 `adb sideload`。
> 第一個 boot 會 `dex2oat`，1 GB RAM 可以 **10–30 分鐘**，期間 `adb` / `sys.boot_completed` 都冇，唔好以為死咗。

## 5. Root 包（必須排喺 ROM 之後）
```bash
# 入 TWRP: adb reboot recovery（或者手機機撳 Home+VolUp+Power）
adb push addonsu-15.1-x86-signed.zip /data/media/0/addonsu.zip
adb shell md5sum /data/media/0/addonsu.zip        # 84479f26b072826e9fcc120668caaae5
adb shell twrp install /data/media/0/addonsu.zip  # 期望 script succeeded: result was [1.000000]
adb shell "twrp mount system" && adb shell ls -l /system/xbin/su    # 432172 bytes
adb reboot
```
`twrp` 就係 TWRP 嘅 openrecoveryscript CLI，全部 non-interactive，唔使摸螢幕。

## 6. 擰 root 開關（呢步我哋代唔到你）
部機：**`Settings → System → Developer options → Root access` → `Apps and ADB`**
（LineageOS 官方 changelog 講咗呢個開關唔可以再用 `adb shell` 改，一定要喺 device 擰。）

覆核：
```bash
adb shell su -c id     # uid=0(root) gid=0(root) context=u:r:sudaemon:s0
```

## 7. 一次過覆核清單
```bash
adb shell "getprop sys.boot_completed"            # 1
adb shell "getprop ro.build.version.release"      # 8.1.0
adb shell "getprop ro.lineage.version"            # 15.1-UNOFFICIAL-santos10wifi
adb shell "mount | grep ' /data '"                # f2fs
adb shell "getenforce"                            # Permissive（呢個 port 預設）
adb shell "dumpsys package com.android.webview | grep versionName"   # 100.0.4896.127（唔准更新）
adb shell su -c id                                # uid=0(root)
adb shell "su -c 'dd if=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/RECOVERY of=/data/local/c.img bs=8192 count=1280; md5sum /data/local/c.img'"
```

## 8. adb / busybox 呢啲嘢會整死你（實測中伏位）
| 位 | 老實講 |
|---|---|
| `adb shell su -c "dd if=… of=…"` | 會被 split 成多個 arg，死喺 `Unknown id: if=…`。要用 `adb shell "su -c '…'"`（成條包俾 device shell） |
| `adb pull x /c/dir/f` | adb 唔會 translate MSYS path，要寫 `C:/dir/f` |
| `adb root` 之後 | shell 會靜住 timeout；`adb kill-server` 先救返 |
| device shell 冇 `strings`／`sort -h` | 全部做 locally，唔好指望 busybox |
| `twrp wipe data` | **冇 any 確認 prompt**，即刻做，而且只 wipe media以外嘅嘢 |
| `adb shell twrp sideload` | 會 Kill adbd 而且 PC 通常返唔到；要 sideload 就手動 swipe |
| block path 有 `:` | 喺 device 單引號入面唔使 `\` 逃義 |
