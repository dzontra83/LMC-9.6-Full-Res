# X96_368 — tele first-shot crashes: first 50 MP shot of a session at 1/50 s

Exact parent: **X96_367** (`88b9d885…d0`, classes5 `ec84f252…1597`). Only `classes5.dex` changes (`balET254`,
`balISO254`, `fire150`, `apply`; `run` only for the startup marker). On by default; off file in `Download/`.

Logs: the other X300U on 367 (`x96 (2)`, 15 Dec 08:14–10:13, plus 8–14 Dec on older builds) and the owner's (`x96`,
14 Dec 14:19 – 15 Dec 10:32, builds 364–367), plus the owner's two tele GR1 ZSL shots of 15 Dec 10:31.

## Tele: first 50 MP shot of a camera session at most 1/50 s (off: `x96_telefirst368_off.txt`)

The "first shot crashes": the camera driver dies 150–450 ms after our **first** 50 MP request of a session
(torch-status storm for every camera, `Camera 5 error 4`, GCam finishes the activity; our retry then finds the device
closed, the shot is lost). The request order (GCam still, our 50 MP frame, GCam still, viewfinder) is the same in good
and bad shots, and nothing in 365–367 touches it. What separates them is the shutter of that first 50 MP frame:

| Tele ZSL, both phones, 12–15 Dec | Shots | Driver died |
|---|---|---|
| first shot of a session, exactly 33.3 ms (363's 1/30 s stretch; viewfinder at 10 ms in all 4 failures) | 16 | **4** (other 09:36:39, 09:40:55, 10:12:47; own 10:04:59) |
| first shot of a session, any other shutter (8–20 ms before 363; 21.6, 28.9, 39–50 ms) | 32 | 0 |
| 2nd and later shots of a session at 33.3 ms | 6 | 0 |
| main camera, first shots at 33.3 ms | 6 | 0 |

(All 4 failures landing in the 33.3 ms group by chance: p ≈ 0.01.) The 1/30 s stretch came with 363 (14 Dec 14:22);
before it the tele's first shots ran at 8–20 ms and never failed.

So for the tele and teleconverter (IDs 5 / 9) only the **first** 50 MP shot of each camera session is stretched to at
most 1/50 s (the 362 rule); from the 2nd shot of the session on it is 1/30 s as in 363 (less grain). Same ET × ISO,
ISO floor 50; manual, ISO ≤ 50 and the 209 ISO-capped shutters (39–50 ms) unchanged; main / UW unchanged.
- `balET254` / `balISO254` pc 94 (the tele cap): cap 20 ms when `X96FS368` is not set.
- `fire150` pc 3170 (where every burst path meets, also the 366 held burst) sets `X96FS368`; `apply`'s
  `onConfigured` branch clears it (new session) before `reset150`.
- Log: `X96_368 tele: first 50 MP shot of this camera session, shutter max 1/50 s …` (twice per such shot: viewfinder
  policy and GCam plan).
- Example, failure 09:36:39 (plan 12.5 ms ISO 324): 367 sent 33.3 ms ISO 121, 368 sends 20 ms ISO 202.

Not covered: the other phone's HDR+e first shot of 09:12:44 (366 hold active, driver died 2.6 s after the burst,
2755 MB free) is a different pattern (like the 14 Dec night HDR+e freezes); 366's stall recovery handles it.

## The two tele shots (10:31:34, 10:31:55) — "too bright and off": no code change

- Exposure is GCam's own plan: 37 ms @ ISO 1062 (TET 791 / 806) delivered as 49.4 / 50.4 ms @ ISO 800 (209 cap, same
  TET); viewfinder TET 819 / 899. Nothing in 365–367 touches tele ZSL.
- RAW is clean: RAW_PROBE darkest 2 % blocks at 78 / 90 / 90 / 80 DN (R Gr Gb B), 0.5th percentile 74–85 DN, black 64;
  neutral after white balance → real dark objects, black level right; white 1023, no clipping.
- GCam rendered the beige-wall scene bright: predicted brightness 151 / 155, the highest of 80 decoded shots
  (`tools/makernote/hdrp_summary.py`). Our tele offset: −0.02 / −0.09 EV (the scene metered 4.1e10 / 4.5e10, just
  where 233's indoor-0 band ends and the ramp to −0.3 begins).
- Flat look: GCam's dehaze curve is identity (`t0=0, t1=0`) in every decoded shot of this lib; these two have the
  largest haze measure of the 80 (7–9 vs ≤ 4.5): a bright exposure of a low-contrast scene lifts the blacks.
- EXIF ExposureBias −1/6 on 10:31:55 is **not** the EV slider: in all 90 decoded photos EXIF equals GCam's shot EV
  (maker note `/13/1/5`, our 230 / 231 offsets included) rounded to the 1/6 EV AE step — GCam writes its own shot EV
  into the viewfinder request. −1/6 there is the −0.0865 tele offset. (A "slider fix" reading that value back was built,
  caught by this check and dropped: it would have fed the offset into itself.)

## Test

1. Tele (and teleconverter), ZSL, indoors under lamps: open the camera and take the first shot right away, many times
   (also after a lens switch). Expect no crash, the `X96_368 tele: first 50 MP shot` line, and the 2nd shot of the
   session at 1/30 s (`X96_283 … ET=33333333`).
2. Off file restores 367. Send `x96.txt` (both phones).

## Build and checks

`python3 build368.py XENIUS_X96_367_UNSIGNED.apk XENIUS_X96_368_UNSIGNED.apk`
- Asserts the original instruction at every insertion point; only the four methods (+ marker) differ; all branches land
  on instructions; try ranges cover the new code; APK byte equality / alignment.
- `test368.py`: 23 checks, run on the built instructions in a small Dalvik interpreter (first-shot cap on '5' / '9'
  incl. the 09:36:39 and 10:04:59 requests, later shots = 367's request, off file, teleslow362 off, main / UW / manual /
  ISO ≤ 50 / ISO-capped unchanged, same ET × ISO). It fails on 367 as expected.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); disassembly of every changed spot read.
- classes5 SHA256 `7a06250e0696c0d1034a72415d0b4baa4c4c65ba0a07f664da762f4822499b07`
- APK SHA256 `0020a20b00d94f013c64b35abc61b6e5fed0fc6408e1c32f971fbcf9ea2bcc85`
- Sign with `apksigner … --alignment-preserved true`.
