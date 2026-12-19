# X96_428 — P2 (DCG) shoots HDR+ Enhanced (fresh frames at GCam's plan)

Parent: X96_427 unsigned APK `9ac09c57…` (classes5 `6911585f…`). Output: APK `dbde1f65…`, classes5 `bddb2ad7…`
(full hashes in `SHA256SUMS.txt`). Only `classes5.dex` changes: `Lacquire;->pf()` and the two Experimental menu
handlers `LX96E;->onClick`.

```sh
python3 build428.py XENIUS_X96_427_UNSIGNED.apk XENIUS_X96_428_UNSIGNED.apk
unzip -p XENIUS_X96_428_UNSIGNED.apk classes5.dex > 428_classes5.dex && python3 verify428.py 428_classes5.dex
```

## Why

2026-12-19 13:39:59, DCG main 12 MP, room with a bright window (x96 0ff358a8, GCam DNG + RawR DNG of the same view):

| | Exposure | Sky in the RAW |
|---|---|---|
| GCam ZSL frames (vivo AE, viewfinder) | 10.0 ms ISO 406 | 69 % at the clip point, G = B → grey |
| GCam's own plan (147 / 336) | 10.0 ms ISO 93 → 2.33 ms ISO 400 | (requested, not the merge base) |
| RawR | 3.3 ms ISO 401 | 12 % clipped (brightest clouds), blue |

Same gain, brightness ratio = shutter ratio: the DCG data is fine. The shot was ZSL ("Bento off for this ZSL shot",
`max payload frames = 2`), and in 12 MP DCG GCam does not steer the viewfinder exposure (libgcam: `viewfinder_short_tet
(0.000ms)`), so ZSL frames never carry its highlight-protecting plan. DCG adds range at the low end; it cannot save a
sky that is clipped at capture. HDR+ Enhanced (`pref_camera_hdr_plus_key = 'on'`) takes every frame fresh at the plan
(through 335 / 336 / 337 as before), which is how FullRes 50 MP already shoots.

A per-shot ZSL → PSL switch would need GCam's `Lldj.a` (classes2), whose decision comes before the plan exists; this
build stays in classes5.

## What (inside `pf()`, next to 427)

- P2 selected, 426 on, 428 on, HDR+ mode not `'on'` → save it in `x96_p1_hdrplus428`, set `'on'`, commit.
- P2 with 428 switched off, or not on P2 (or 426 off) → if `x96_p1_hdrplus428` is not empty: write it back, clear it,
  commit.

Reflection-only `putString` (no new method IDs), as in 427. The commit re-enters `onSharedPreferenceChanged` → `chk()`
→ `pf()`, which then writes nothing. If HDR+ Enhanced was already on in P1, nothing is saved and it stays on.

## Off switch

Experimental menu, 8th checkbox **"P2 (DCG) uses HDR+ Enhanced (428 off)"**: checked = off (marker
`x96_p2hdre428_off.txt`; an empty Download file of that name also works). Turning it off while on P2 puts your HDR+
mode back at once.

## Host checks (2026-12-19)

Reproducible (two runs, identical APK). Every other method identical to 427. tyck / outsck / dexlayck / refck:
0 problems (249 methods). `verify428.py` interprets `pf()` with a fake SharedPreferences through 14 profile / mode /
switch steps (incl. HDR+ off or already Enhanced on P1, 428 and 426 switched off on P2) with the re-entry after every
commit: at most two commits per switch, no loop. Menu: 8 items, index 7 = the 428 marker in both handlers.

## Test on the phone

1. P1 → P2: the HDR+ icon should change to Enhanced; P2 → P1: back to what it was.
2. Same window scene on P2: x96 should show `max payload frames = -1 -> 12 MP HDR+e: 25`, PLAN frames ~2–3 ms at
   ISO ~400 (after 336), and the DNG EXIF should match (not 10 ms). Sky should be blue, like RawR.
3. Watch: shutter lag (25 fresh frames; in daylight ~0.2 s of capture), night capture time on P2 (25 long frames),
   and colour saturation of HDR+e DCG against the old ZSL shots (the DCG audit noted the driver gives still frames a
   weaker colour matrix — unverified).
