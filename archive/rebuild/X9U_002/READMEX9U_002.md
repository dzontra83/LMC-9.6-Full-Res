# X9U_002 — OPPO Find X9 Ultra, fixes from the X9U_001 test

Exact parent: **X96_357** (`780880d3…3bf3`, X300U noise-model fix). Only `classes5.dex` changes. X9U only.
Contains everything from X9U_001 (lens roles, qti full-res `mode_index` on the burst, no vivo keys, plan ISO 12800;
see `../X9U_001/READMEX9U_001.md`) plus X96_357's noise defaults, plus:

| # | X9U_001 problem (tester log 13 Dec 23:18–23:28) | X9U_002 change |
|---|---|---|
| 1 | Main 50 MP frames rejected: static metadata said 4080×3064 ("Old burst?"), because the 306 hook keys on the real id (2) | `apply` 'sensor' hook: `X96SM` = lens role (2→3, 3→4, 4→5), so main gets 8160×6128, UW 8192×6144, teles 8160×6144. Log `X9U_002 static metadata role N` |
| 2 | HDR+e: GCam's own 12 MP still requests failed once our full-res burst ran (HAL sensor-mode conflict) | `fire150`, GCam still request (intent 2): `com.qti.sensorbps.mode_index` set by the session device's real id (13 / 5 / 8 / 25), as the old X9U port did. Logged on the `X96 gcam still request` line: `X9U_002 still request qti mode_index=N` |
| 3 | ZSL frames 3–5× darker than GCam's (viewfinder ISO 9 000–16 000, our caps 3200) → base frame rejected | viewfinder-policy ISO caps in `fire150` 3200 → 12800 (both paths) |
| 3b | X96_209 caps (main ≤ 1600, tele ≤ 800) | off (the `x96_iso_cap209_off.txt` branch is unconditional in `balET209` / `balISO209`) |

Not changed / still open:
- **Black level**: RAW_PROBE darkest blocks 0 on X9U (vivo ~64). If base frames are still rejected or shadows clip
  after this build, the 50 MP black level (GCam told 64, frames maybe 0) is next — needs a test log first.
- **App restarts on lens switch**: in the X9U_001 log these are `EXIT_SELF` with no X96 restart line before them
  (`X96_076 Resolution toggled` never appears), so it is not our `chk` / `rst`. Likely LMC's own restart on a
  per-lens config change (check the X9U XML / LMC per-lens settings). Wait for the JPEG before switching lens.

Test: main and 230 mm, GR3 / GR1, ZSL and HDR+e, waiting for each JPEG; send `Download/x96.txt`.
Expect `X9U_002 static metadata role 3` (main), `RAW50 active metadata width=8160 height=6128`, no "Old burst?",
`X96 gcam still request … X9U_002 still request qti mode_index=13`, no `reason=0` capture failures.

`python3 build_x9u_002.py XENIUS_X96_357_UNSIGNED.apk XENIUS_X9U_002_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); all other methods equal; disassembly of the new blocks read.
- classes5 SHA256 `0e03c75c441608d6c699bef43e49797635e4bd60de835459a5af8dc14dbd8ab1`
- APK SHA256 `88bf4da25463c01bbb9a0b6802ba45d95562305b467e152eb4a8988d33125a25`
