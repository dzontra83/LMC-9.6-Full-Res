# X96_361 — opt-in longer ZSL shutter on the tele

Exact parent: X96_360 (`aa1554a7…3759`). Only `classes5.dex` changes (`balET254`, `balISO254`, startup marker).

Owner 2026-12-14: tele GR1 shot at 1/116 s ISO 214 vs RawR 1/30 s ISO 50 — same light (ET×ISO 1.84 vs 1.67), only
the split differs. 254 / 283 already trades ISO for shutter in ZSL (same ET×ISO, ISO floor 50, shutter ≤ 33.3 ms) on
main and UW only. 361 adds the teles (X96ID '5', '9') **only with `Download/x96_teleslow361_on.txt`**, shutter cap
**20 ms (1/50 s)** against hand shake. Off = exactly 360. Log: the existing `X96_283 main/UW ZSL longer shutter ET=… ISO=… -> ET=… ISO=…`
line now also appears for the tele when the switch is on.

`python3 build361.py XENIUS_X96_360_UNSIGNED.apk XENIUS_X96_361_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems; only the two methods (+ marker) changed; disassembly read.
- classes5 SHA256 `79af620ff5601d46ab71871f746bfa98e98bda3d0bb169f623cfdd94937f8b32`
- APK SHA256 `e9b4d3c09feafb44bb8d2d3aeee1b3cc4454817c779714f297cfd5a7c7a35671`
- Sign with `apksigner … --alignment-preserved true`.
