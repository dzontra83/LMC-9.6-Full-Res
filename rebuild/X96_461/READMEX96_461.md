# X96_461 — normal 50 MP shots skip the first-frame wait (shutter delay)

Parent **X96_460**. Owner: "shutter button is slow" in the 50 MP main profile; 418 must stay, first shot after opening only.

## Evidence (owner logs, time from the press to the frame GCam used as base)
| 35 mm, first shot after opening | Shots | Median | Range |
|---|---|---|---|
| X96_460, 2026-12-23 / 24 | 7 | 1.50 s | 1.45–1.70 |
| X96_460 + `x96_gentle329_off.txt`, 2026-12-24 10:47 | 5 | 0.97 s (incl. 0.1–0.2 s AE guard) | 0.95–1.02 |

Where the 1.5 s went: app 0.1, viewfinder frames in flight 0.1, sensor 12 → 50 MP about 0.35, 418 decision frame about 0.25 (35 / 85 mm:
gap 0.6 s, 14 / 200 mm without it 0.35 s), 329 wait 0.54–0.65, base frame 0.1–0.2. GCam drops frame 0 and picks its base from frames 1–5,
so the wait between frame 0 and 1 is part of the delay. Other lenses on 460: 14 mm 1.3 s, 85 mm 1.7 s; one warm 14 mm shot 0.76 s.
The wait was made for the first long HDR+ Enhanced burst (329: about 2 of 9 froze); since 358 / 390 it also ran for normal shots.

## Change (classes5)
| Shot | 460 | 461 |
|---|---|---|
| normal, first of a camera session | 418 (35 / 85), 1 frame, wait, rest | 418 (35 / 85), **whole burst at once** |
| normal, later | whole burst, no 418 | same |
| HDR+ Enhanced | first one waits | same |
| after a lost / failed frame or a restart | protected again | 418 again, no wait |

- `Lacquire.fire150` before old 3592: not HDR+E → log, `X96C461` pending, jump to 3752 (the path of 411 warm shots).
- `LX96C.result150` before old 48: pending → `X96W411` = session, the same moment 329's block sets it. Without this 418 would run on every shot
  (as it does with `x96_gentle329_off.txt`).
- Off: empty file `x96_wait461_on.txt` = 460. **Delete `x96_gentle329_off.txt`**: it also removes the wait of HDR+E and brings 418 back on every shot.
- Log: `X96_461 normal 50 MP shot: first-frame wait skipped, whole burst sent (first shot of this session)`.

```sh
python3 build461.py XENIUS_X96_460_UNSIGNED.apk XENIUS_X96_461_UNSIGNED.apk
unzip -p XENIUS_X96_461_UNSIGNED.apk classes5.dex > c5.dex && python3 verify461.py c5.dex      # parent: verify461.py c5_460.dex 460
```
Reproducible. Only `fire150`, `result150` and the marker text in `run` change; only classes5.dex differs. `verify461.py` runs whole shot
sequences (35 cases: lenses, second shots, reopening, lost frames, HDR+E, markers). outsck / dexlayck / refck 0, tyck = 455's 3 old notes.
Not run on the phone yet. Not covered by the marker test: 14 / 85 / 200 mm, dark scenes, a first shot right after the vivo camera.
