#!/usr/bin/env python3
"""boot_image_inspect.py — 睇清楚一個 Android boot image（例如 TWRP recovery image /
recovery 分區 dump）入面係乜：header、ramdisk 壓縮格式、TWRP/Lineage 版號、md5。

用開 Samsung x86 (santos10) 因為佢冇 fastboot，只能靠 dd + 自己覆核。

    python3 boot_image_inspect.py twrp-3.4.0-3-santos10wifi.img
    python3 boot_image_inspect.py recovery_dump.bin --grep TWRP
    python3 boot_image_inspect.py recovery_dump.bin --dump-ramdisk ramdisk.cpio

注意：分區大過 image 嘅時候（Tab 3 10.1：RECOVERY=20 MB、image=10 MB），
成個分區嘅 md5 永遠唔會 equal image md5 —— 想覆核就 dd 頭 10 MB：
    dd if=<RECOVERY> of=chk.bin bs=8192 count=1280
"""
import argparse
import gzip
import hashlib
import lzma
import os
import re
import struct
import sys
import zlib

MAGIC = b"ANDROID!"


def md5(path, n=None):
    h = hashlib.md5()
    with open(path, "rb") as f:
        data = f.read(n) if n else f.read()
    h.update(data)
    return h.hexdigest()


def parse_header(raw):
    if raw[:8] != MAGIC:
        sys.exit(f"唔係 Android boot image（{raw[:8]!r}）")
    (kernel_size, _kaddr, ramdisk_size, _raddr, _s_size, _s_addr,
     _tags, page, hdr_ver) = struct.unpack("<9I", raw[0x08:0x2C])
    name = raw[0x30:0x40].rstrip(b"\x00")
    cmdline = raw[0x40:0x240].split(b"\x00")[0]
    return dict(kernel=kernel_size, ramdisk=ramdisk_size, page=page or 2048,
                hdr=hdr_ver, name=name.decode(errors="replace"),
                cmdline=cmdline.decode(errors="replace"))


def ramdisk_bytes(raw, h):
    off = h["page"] * (1 + (h["kernel"] + h["page"] - 1) // h["page"])
    blob = raw[off:off + h["ramdisk"]]
    return off, blob


def inflate(blob):
    """回傳 (decompressed, format)。支援 xz / gzip / raw-deflate / lzma-alone / none。"""
    tries = [("xz", lambda: lzma.LZMADecompressor().decompress(blob)),
             ("gzip", lambda: gzip.decompress(blob)),
             ("deflate", lambda: zlib.decompress(blob[10:], -15)),
             ("raw-deflate", lambda: zlib.decompress(blob, -15)),
             ("lzma", lambda: lzma.decompress(blob)),
             ("none", lambda: blob)]
    for fmt, fn in tries:
        try:
            out = fn()
            if out:
                return out, fmt
        except Exception:
            continue
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--grep", default="TWRP", help="ramdisk 入面搵邊個字串（default TWRP）")
    ap.add_argument("--dump-ramdisk", metavar="OUT", help="save 解開嘅 ramdisk（cpio）")
    ap.add_argument("--first", type=int, default=0, help="只處理首 N bytes（覆核 10 MB image 用）")
    a = ap.parse_args()

    raw = open(a.image, "rb").read()
    print(f"file            : {a.image}  ({len(raw):,} bytes)")
    print(f"md5 (whole file): {md5(a.image)}")
    if a.first:
        print(f"md5 (first {a.first:,} B): {md5(a.image, a.first)}")

    h = parse_header(raw)
    print(f"header          : v{h['hdr']}  page={h['page']}  name={h['name']!r}")
    print(f"kernel          : {h['kernel']:,} bytes")
    print(f"ramdisk         : {h['ramdisk']:,} bytes  cmdline={h['cmdline']!r}")

    off, blob = ramdisk_bytes(raw, h)
    print(f"ramdisk offset  : {off:,}  magic={blob[:4].hex()}")
    data, fmt = inflate(blob)
    if data is None:
        print("ramdisk         : 解唔到（可能 encrypted / 其他格式）")
        return
    print(f"ramdisk         : {len(data):,} bytes decompressed ({fmt})")

    ver = (re.search(rb"ro\.twrp\.version\x00(\d[\d.\-]*)", data)
           or re.search(rb"ro\.twrp\.boot\x00(\d[\d.\-]*)", data)
           or re.search(rb"Starting TWRP (\d[\d.\-]*)", data))
    print(f"TWRP version    : {ver.group(1).decode() if ver else '（搵唔到 ro.twrp.version）'}")
    for tag in (b"twrp", b"TWRP", b"teamwin", b"LineageOS", b"lineage", b"CyanogenMod"):
        c = data.count(tag)
        if c:
            print(f"  {tag.decode():<12} x{c}")

    fstab = re.search(rb"etc/recovery\.fstab", data)
    if fstab:
        seg = data[fstab.start():fstab.start() + 1500]
        lines = [l for l in re.split(rb"[\x00\x0a]", seg)
                 if re.match(rb"^/[a-z]", l) and b"blk" in l]
        print("recovery.fstab  :")
        for l in lines[:12]:
            print("   ", re.sub(rb"\s+", b" ", l).decode(errors="replace"))

    if a.dump_ramdisk:
        with open(a.dump_ramdisk, "wb") as f:
            f.write(data)
        print(f"wrote {a.dump_ramdisk} ({len(data):,} bytes)")

    pat = a.grep.lower()
    hits = sorted({m.decode(errors="replace") for m in
                   re.findall(rb"[A-Za-z0-9_./+\-]{4,80}", data)
                   if pat in m.decode(errors="replace").lower()})[:25]
    if hits:
        print(f"path/string matches for {a.grep!r}:")
        for x in hits:
            print("   ", x)


if __name__ == "__main__":
    main()
