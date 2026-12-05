# X96_227 — 225 AF behaviour back + dark mode waits for tap focus

Owner: "Still wrong" (log 2335dccb, tele in the dark, first session 225, second session 226).
Base is X96_225 (`../history/X96_225.md`); X96_226 is reverted (`../history/X96_226.md`). Native lib identical to 219.

## What the log showed

- **226 continuous-picture AF** (tele, dark): scans of 3.7 s and 1.7 s that ended at **infinity**
  (fd 0.0057 and 0.0002 dioptres while the subject was near 0.5–0.8), and a 4.4 s hunt. Worse than 225's
  continuous-video. Reverted.
- **226 12 fps floor**: no effect. The exposure was 80 ms, which already fits under 1/12 s; viewfinder frames stayed
  110–140 ms apart in both builds; ISO was already at its 12800 ceiling, so a higher floor would only darken the
  preview. Reverted.
- **Tap focus**: in 225 it locked in 1.15–1.45 s. In the darker 226 session the scan ran past 2 s, and the dark-mode
  gate (2 s after the tap) switched to continuous-video **while the tap scan was still running** ("dark on" with
  af=3 at +3.4 s and +2.0 s). The tap never reached FOCUSED_LOCKED. This is a 136 bug that only shows when the scan
  is slow, so it is fixed here.

## Change (vf_gen.py, class X96V, `sm` dark gate)

Dark mode still needs 2 s after a tap, exposure ≥ 30 ms and ISO ≥ 1600, and now also: not while GCam's tap AF is
scanning (`CONTROL_AF_STATE` 3, ACTIVE_SCAN), up to 6 s after the tap. A finished tap (locked or failed) enters dark
mode as before. All cameras. Off: `x96_tapwait227_off.txt`.

## Tests

- `tyck.py` / `refck.py classes5_227.dex`: 205 methods, 0 problems (the build script runs both).
- `test_227.py`: 10 checks on `sm` (af 3 at 2.5 / 5.9 s stays normal, 6.1 s enters dark, af 4 / 5 enter at 2.5 s,
  2 s rule, off marker, bright scene, no tap). The first check fails on the 225 DEX.
- test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200, test_201, test_bento191,
  test_pace199, test_zsl186 pass.

## Build

```
python3 patch227.py vf_gen.py          # from the 225 vf_gen.py (1fa88d9c…) -> 83e3d420…; helper_gen.py unchanged (b713f579…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_227.dex
python3 sysz_run.py build_x96_227.py rebuilt_174.apk XENIUS_X96_227_UNSIGNED.apk
```

classes5_227.dex b0a29738…, APK ee21b38eef276bd8331f57a00b2ca649161f8b4053726cb4d98ac2fe7deb91de (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
