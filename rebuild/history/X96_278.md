# X96_278 — highlight priority (opt-in)

Base: X96_277 (`../history/X96_277.md`).

## Why

- Owner 14:34: "Try, let's see".
- X200U owner 14:22–14:23: RawR shoots every 50 MP frame at the same darker exposure (about −2 EV) and lifts it with
  tone mapping and local adjustments, with no bracketing.
- GCam's HDR+ is built the same way (darker frames, tone-mapped up). So with a lamp in the frame we give it darker
  frames instead of rebuilding colours (276 looked wrong on the phone).

## Change (`patch278.py`, `N.lf`)

- **`hp278`:** with the switch on, every 8th RAW_SENSOR frame of GCam's 'raw' stream (viewfinder / ZSL ring) is
  sampled by `N.lf`. It counts every 4th pixel of every 4th row ≥ 1000 of 1023 and stores the share ×1e5 in
  `X96HI278`.
- **`ev278`** runs at the end of the 230/231 ZSL EV curve (main 3 / tele 5).
  - It turns on at ≥ 10 (0.01 % of samples clipped, a lamp in the frame) and off below 3. The gap (hysteresis) keeps
    it from flapping when the darker viewfinder makes the lamp less clipped.
  - While on, the offset is 1.0 EV lower:

    | Scene | Normal | With a lamp |
    |---|---|---|
    | Main indoor | −0.5 | −1.5 |
    | Main daylight | −0.2 | −1.2 |
    | Tele indoor | 0 | −1.0 |

  - Each change is logged: `X96_278 highlight priority ON/OFF`.
- **Switch:** Download/`x96_hp278_on.txt` or "Highlight priority: −1 EV with a lamp in the frame (278)" in the
  Experimental list. Off by default; manual shutter and HDR+e are unaffected, as for 230.

## Expect

The lamp clips less and keeps more of its colour. Shadows are lifted more by GCam, so expect a bit more noise there,
the same trade RawR makes. Not device-tested.

## Build

```
python3 patch278.py helper_gen.py      # da7a81ba4a7d -> bbc8dc46a61f
clang … -o libtbin.so tbin/tbin.c      # 581cac489ec8
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_278.dex    # 37cd1f3eda1b
python3 sysz_run.py build_x96_278.py rebuilt_174.apk XENIUS_X96_278_UNSIGNED.apk   # a4798126b9f2…
```
