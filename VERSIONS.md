# 版本記錄（VERSIONS）— 呢部機實際係咩

全部從真實_device_ `getprop` / `dumpsys` / `mount` / partition dump 攞，2026-12-30/31（UTC+8）。
Device：**Samsung Galaxy Tab 3 10.1 Wi-Fi，GT-P5210，codename `santos10wifi`**

## 而家行緊嘅嘢（flash 完之後）
| 項 | 值 | 邊度覆核 |
|---|---|---|
| Android version | **8.1.0**（Oreo，Go edition ROM） | `getprop ro.build.version.release` |
| API level | **27** | `getprop ro.build.version.sdk` |
| ROM | **LineageOS 15.1 Go — v2.8 (UNOFFICIAL)** | `getprop ro.lineage.version` = `15.1-UNOFFICIAL-santos10wifi` |
| Build ID | `OPM7.181205.001` | `getprop ro.build.display.id` = `lineage_santos10wifi-userdebug 8.1.0 OPM7.181205.001 release-keys` |
| Build type / tags | `userdebug` / `release-keys` | `ro.build.type`, `ro.build.tags` |
| ROM build date | **2026-08-21**（v2.8 release 日期 2026-12-18） | `getprop ro.build.date` |
| CPU ABI | `x86`（Intel Clovertrail+），`abilist = x86, armeabi-v7a, armeabi`（Houdini ARM 翻譯） | `ro.product.cpu.abilist` |
| SELinux | **Permissive**（呢個 port 預設，唔係 enforcing） | `getenforce` |
| /data filesystem | **f2fs**（installer 做 clean flash 時 format） | `mount \| grep ' /data '` |
| WebView | `com.android.webview` **100.0.4896.127** ← 唔准更新過呢個版 | `dumpsys package com.android.webview \| grep versionName` |
| Recovery | **TWRP 3.4.0-3**（unofficial，santos10-dev port） | recovery 入面 `getprop ro.twrp.version` |
| Root | LineageOS su addon（addonsu-15.1-x86）→ `/system/xbin/su`，432,172 bytes | `ls -l /system/xbin/su`；`su -c id` → `uid=0(root) ... context=u:r:sudaemon:s0` |
| Kernel | 作者聲明：**3.4.113**（prebuilt，GCC 12.3.0 linaro）— *未喺 device 覆核*，自己 check：`adb shell uname -r` | changelog |

> Kernel 版本嗰行我標明「未覆核」：ROM flash 之後我有讀 `getprop`，但 `uname -r` 我冇喺 P5210 上攞
 （我哋中途接住嘅係另一部機）。要補就接返 P5210 行 `adb shell uname -r`。

## 改機前嘅狀態（記錄低，方便日後对照）
| 項 | 值 |
|---|---|
| 原本 ROM | CyanogenMod 12.1 `cm_p5210-userdebug`（Android 5.1.1，`LMY48B`，`test-keys`，build 2015-09-22） |
| 原本官方指紋 | `samsung/santos10wifixx/santos10wifi:4.4.2/KOT49H/P5210XXUBOB1:user/release-keys` |
| Bootloader | **P5210ZCUAND1** ← 日後返官方 firmware 就靠呢個 |
| 原本 recovery | TWRP **2.8.7.1**（OmniROM 5.1.1-20150922-p5210-HOME 基礎，2018 年已經裝咗） |
| 改機 flag | `ro.boot.emmc_checksum = 3`（已 Custom，唔可逆） |
| 分區 map | `RECOVERY=mmcblk0p11(20M)`、`BOOT=p10`、`EFS=p2`、`SYSTEM=p8(2.4G)`、`CACHE=p6(350M)`、`USERDATA=p9(11.8G)`；by-name path `/dev/block/pci/pci0000:00/0000:00:01.0/by-name/` |

序號我唔放呢度（`adb devices -l` / `getprop ro.boot.serialno` 自己機上攞，public repo 唔好寫序號）。

## flash 用了嘅檔案（全部 mirror 咗喺呢個 repo，出處見 `NOTICE_MIRRORS.md`／`SOURCES.md`）
| 檔 | 大細 | SHA256 | MD5 |
|---|---|---|---|
| `lineage-15.1-santos10wifi-oreo-v2.8-xda.zip` | 509,536,750 | `9426b004d2eb81e02fabaad64bffffe33a921ffea2beac30aeb5c06611e25bef` | — |
| `addonsu-15.1-x86-signed.zip` | 1,138,776 | `bebc92b8f6b46403a1c54bcb40b53c9ff79607d42d89e59b42849a2c0661f1f1` | `84479f26b072826e9fcc120668caaae5` |
| `twrp-3.4.0-3-santos10wifi.img` | 10,485,760 | — | `81f5a4156a6a84d7308bb30a3a1d1d29` |
| `addonsu-remove-15.1-x86-signed.zip`（移除 root 用） | 942,555 | `b5cef6ddbc2c1b8f84e04546a945e31b34dd6bf0b07936ea78a01cc226b0af77` | — |

## 一個 flash 之後先至啱嘅 flash 順序（呢個 sequence 我用錯過）
```
Format Data(yes)  →  sideload ROM  →  reboot recovery  →  twrp install addonsu  →  reboot
                                          ↑ ROM flash 會 format /system，
                                            所以 root 包一定要排 ROM 之後，否則會被清走
```
