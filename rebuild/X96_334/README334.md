# X96_334 — lamp plateau detector: bump or spike

Exact parent: X96_333 (`82381f3e…7f68c`). Changes: the native region of `lib/arm64-v8a/libx96cfa187.so` (same VA 0x277d0,
same entry `wrap333` = `Java_X96Cfa187_c`) and the startup marker (`…; X96_334 lamp detector: bump or spike; …`).
The crg212 hook and the switch `Download/x96_lamp333_on.txt` are unchanged from 333.

## 333 result (owner 2026-12-12 19:51)
`X96_333 LAMP_RGB` on the phone: main ZSL changed=783 588 (21 ms), main HDR+e 227 399 (18 ms), tele HDR+e 876 284 (20 ms):
spots 254/254/254 or 255. Tele ZSL: **changed=0**, spot left at 214/201/221 — a small clipped core (0.5 % of the frame)
on a large halo failed the bump test (band ≥ 2.5× the 10 levels below).

## Change
Plateau accepted when the cliff tests pass and **either** the bump test **or** a spike test passes: mean of the 4 top
levels ≥ 1.5× the mean of the 8 levels below them. Measured on the owner JPEGs: lamp shots 1.55–35, tele ZSL 1.90,
storage-room wall 1.28 (stays untouched; with a 1.2 threshold it would have been brightened).

## Evidence
Host build of the same source vs `native/ref333.py`: 63 owner JPEGs (incl. 19:51), **0 mismatches**. Fires on all lamp
shots incl. the 19:51 tele ZSL; not on streets, billboard, traffic light, storage room, plain rooms. Code 1376 bytes (limit
2096); tail call to the old 212 code unchanged; no relocations / undefined symbols. tyck / refck / outsck / dex layout 0.
Reproducible.
- classes5 `dd9e0dbffe854b51cdc033b8aa3c9edf2ca061fa2f528ffb5546299eec4a01e9`
- lib `eb900dce87171b3f2ff55752dffbd1233a0ea82247f7855dff11bc81d67ea8e3`
- APK (unsigned) `8dbea843d5d5a05f6bf788b513ebb5e11ec7e553227cfac83eee592a27215413`

Usage: `python3 build334.py XENIUS_X96_333_UNSIGNED.apk XENIUS_X96_334_UNSIGNED.apk`
