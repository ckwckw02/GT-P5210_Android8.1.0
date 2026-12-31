# 萬一死機（unbrick）— 三條由易到難

部機係 Samsung x86／Download mode，冇 fastboot。只要入到 Download mode 就一定義起返。
`adb reboot recovery` 搞唔掂嗰陣，用手撳键：熄機 → **`Home + Vol Up + Power`**（recovery）／
**`Home + Vol Down + Power`**（Download mode warning 畫面 → Vol Up 先入得）。

## A. 係 TWRP 俾人覆寫／boot 唔入 recovery
用 root 直接 `dd` 返我哋確認過嘅 TWRP image（呢個 method 唔使 Odin、唔使 Download mode）：
```bash
adb push C:/path/to/twrp-3.4.0-3-santos10wifi.img /data/local/twrp_new.img
adb shell "su -c 'dd if=/data/local/twrp_new.img of=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/RECOVERY bs=8192; sync'"
# 覆核（10 MB image / 20 MB 分區，所以要 count=1280 先覆核到）
adb shell "su -c 'dd if=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/RECOVERY of=/data/local/c.img bs=8192 count=1280; md5sum /data/local/c.img'"
# 期望 81f5a4156a6a84d7308bb30a3a1d1d29
```
冇 root（boot 唔到 system）→ 用 recovery dump 覆返：**唔好**，呢個情況應該用 Download mode + Odin
flash 一個 `recovery.tar.md5`（TWRP 嗰個 Odin 版、或者 XDA thread 第 2 樓嘅 `Flash with Odin` 連結），
因為 Download mode 先至係最底層條路。

## B. ROM 燒壞／想返官方 4.4.2
1. Download mode（`Home + Vol Down + Power` → Vol Up）。
2. Windows 裝咗 Samsung USB Driver，Odin 见到 `ID:COM` 變藍。
3. 用 SamFw 或 **Frija** 落對應 firmware：model `GT-P5210`，版本對應 bootloader
   `P5210ZCUAND1`、fingerprint `P5210XXUBOB1`（睇返你自己嘅：`getprop ro.boot.bootloader`、
   `getprop ro.build.fingerprint`）。
4. Odin：`AP` 位放入 firmware 檔（多檔就分 `BL/AP/CSC/`...）；**唔好剔 Re-Partition**。
5. 想 clean 過：CSC 用 `HOME_CSC` 會 wipe；用一般 `CSC` 保留 data。
6. 佢 flash 完會自己 reboot；Knox/改機 flag 已经係 Custom，返唔到官方狀態。

## C. EFS 燒壞（Wi-Fi/BT MAC 冇晒、calibration 唔掂）
我哋有兩份 dump（唔放喺呢個 repo，自己機上摞）：
```
efs_backup.bin          MD5 de7d8f826b2eeecc3d1787ed869abb75   # 改機之前
efs_backup_postLOS.bin  MD5 ee6e1a2c1457337233fbbc13addf92ab   # 裝咗 LineageOS 之後
```
還原（**要 root + 自己對返 MD5 先落手**，EFS 錯會搞亂 Wi-Fi calibration，唔係「冇 IMEI 咁簡單」；GT-P5210 本身就無 IMEI）：
```bash
adb push efs_backup.bin /data/local/efs_backup.bin
adb shell "su -c 'dd if=/data/local/efs_backup.bin of=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/EFS bs=8192; sync'"
```
想覆核分區內容：
```bash
adb shell "su -c 'dd if=/dev/block/pci/pci0000:00/0000:00:01.0/by-name/EFS of=/data/local/e.img bs=8192; md5sum /data/local/e.img'"
```
（正常 boot 之後系統會寫 EFS runtime state，MD5 改變係正常，唔代表燒壞；只要仲係 valid ext4 — `53 ef` magic at 0x438 — 就冇事。）

## D. 乜都入唔到（black screen、冇 Download mode）
- 長撳 `Power` 15–20 秒（或 `Power + Vol Down` 撳實）逼熄。
- 換線／換埠：呢部機要 USB **data** cable，唔好用只充電嘅線；尽量直接主機埠、唔好 hub。
- 以上全部冇反应先考慮 hardware（eMMC 死／電池完全冇電，放多陣再試）。
