# NOTICE — 呢個 repo 入面 mirrors 咗嘅第三方檔案（出處 / 授權 / 點覆核）

**全部 binary mirror 都係原樣、冇改動過嘅 upstream 檔案。** 呢度純粹係因為作者
隨時可能會 remove 檔 / 熄 thread（尤其 ROM 嗰個係 2026-12 先開嘅 port），所以自己留低一份。
用之前一定行 `bash verify_hashes.sh`，hash 唔匹配就唔好落機。

## 邊個做咗呢啲嘢（credit）
| 檔案 | 作者 / 出處 | 本 repo 嘅角色 |
|---|---|---|
| `lineage-15.1-santos10wifi-oreo-v2.8-xda.zip` | **MahanYou**（XDA）：<br>thread — https://xdaforums.com/t/rom-8-1-0-unofficial-gt-p5210-lineageos-15-1-go-for-galaxy-tab-3-10-1-wi-fi.4813457/<br>release — https://github.com/ThePharaoh23/santos10wifi-oreo-releases/releases/tag/v2.8 | mirror（原樣、未改）；因為 >100 MB，放喺 **GitHub Release**，唔喺 git branch 入面 |
| `addonsu-15.1-x86-signed.zip`、`addonsu-remove-15.1-x86-signed.zip` | 同上（LineageOS 官方 root addon 嘅 x86 build，由 ROM 作者 repack） | mirror（原樣、未改），放喺 git branch |
| `twrp-3.4.0-3-santos10wifi.img` | TWRP port：**nels83 / santos10-dev team**；檔案上传者 **dpdudek**（AndroidFileHost）：<br>https://androidfilehost.com/?fid=8889791610682909883<br>port thread — https://xdaforums.com/t/recovery-gt-p52xx-unofficial-twrp-3-x-for-samsung-galaxy-tab-3-10-1.3340938/<br>source — https://github.com/santos10-dev | mirror（原樣、未改），放喺 git branch（10 MB） |
| `SHA256SUMS.txt` | upstream 官方 checksum 檔（同上 release page） | 原樣 copy |

## 上游仲要 credit 埋
- **LineageOS** 團隊（ROM 基礎）— https://github.com/LineageOS
- ROM 作者 credits 佢 base 自：**Asus ZenFone 5 (T00F) LineageOS 15.1 x86 port**
  — https://github.com/zenfone-x86/t00f_roms/releases/tag/15.1-20260821
- ROM kernel 源碼：https://github.com/ThePharaoh23/android_kernel_samsung_santos10 （branch `Oreo-8.1`）
- **TWRP / Team Win**（recovery 上游）— https://twrp.me
- Chainfire（CF-Auto-Root，只係文內提及，我哋最終**冇**用佢 — 部機本身已係 custom ROM）

## License
- ROM 作者喺 XDA 帖標明 **GPLv2**（見 thread「Version Information & Source」）。
- TWRP 係 GPLv2+；Android / LineageOS 亦係 Apache/GPL 混合。
- 呢個 repo 得低我哋自己寫嘅 prose 同腳本（其他一切版權隸屬原作者）。
  如果 upstream 作者要求 remove，我會即刻 delete mirror — 直接開 issue 講一聲就得。

## 覆核方法（唔好信人，信 hash）
```bash
bash verify_hashes.sh          # ROM(SHA256) / addonsu(SHA256) / TWRP(MD5) 全部對
```
- ROM 嗰個 509 MB 檔唔喺 branch 入面，所以 verify 之前先由 **Release** 落返同一個檔（或者由 upstream URL）。
- 亦可以直接 compare upstream 發佈嘅 `SHA256SUMS.txt`（喺呢個 repo 根目錄）。
- 分區內容嘅覆核方式見 `GUIDE.md` 第 3 節（`dd ... count=1280` 先至覆核到 10 MB image / 20 MB 分區）。

## 呢個 repo 冇放嘅嘢（同點解）
| 冇放 | 點解 |
|---|---|
| `efs_backup.bin` / `efs_backup_postLOS.bin` | EFS dump 有 Wi-Fi／BT calibration，公開唔應該 |
| `recovery_dump.bin`（舊 TWRP 2.8.7.1） | 486 MB 級同類大檔 + 属于自己部機嘅還原盤 |
| device 序號 | public repo 唔写序號 |
