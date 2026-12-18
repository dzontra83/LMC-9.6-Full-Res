# X96_321 — opt-in stock-like preview AF (no dark-scene AF tricks)

Parent: exact X96_320 (`c4a0bbae…0f67`). Only classes5.dex changes.

## Evidence: `dumpsys media.camera -m 3a,android.jpeg.orientation` (owner, 2026-12-11, dark scene, landscape)
| | stock (com.android.camera) | GCam |
|---|---|---|
| camera id | **2 (logical; physical 3/4/5)**, zoomRatio 1.5 | 3 (physical) |
| streams | 1440×1080 PRIV + 1440×1080 YUV + 8192×6144 YUV reader | preview + RAW16 8192×6144 |
| preview AF | CONTINUOUS_PICTURE, AF/AE regions weight 0, sceneMode FACE_PRIORITY | toggled by us: CONTINUOUS_VIDEO ↔ AUTO hold + AE lock, centre regions weight 1000 |
| AF state in window | never changed (PASSIVE_FOCUSED at 0.18 D); only the HAL-tracked AF region moved | PASSIVE_FOCUSED → PASSIVE_SCAN → AUTO/INACTIVE within 0.8 s; parked at infinity |
| jpeg.orientation | 0 | 0 (318 on) |
Logical request settings otherwise match (no vendor keys printed for either).

## What (Experimental item 9 / `Download/x96_stockaf321_on.txt`)
- `LX96V.ov`: returns before any override (GCam's own AF mode/regions/AE lock untouched). The 318 orientation block runs first.
- `LX96V.sm`: after the 318 block, `m = 0` and return — no dark/hold state machine, no re-sends. AF_FRAME trace (vf) stays.
- Menu item 9 + marker153 entry.

Checks: methods equal; only sm, ov, two X96E onClick, marker153 changed; branches; tyck 0; disassembly read; reproducible.
- classes5 `4a969222e9a2527f3f2346e4f7a1bbe10891003488a387c9dc5f718c59653c58`
- APK (unsigned) `e8c5d0264bfd4e85b01518a1074adfefaf8d41fb64e75ce7442c3c7ef027d435`

## If neither 320 nor 321 fixes it
Remaining structural difference: stock drives the main camera through **logical camera 2** (zoomRatio 1.5), we open
physical 3 directly. The HAL's AF/tracking stack for the logical (SAT) camera may differ from a direct physical open.
