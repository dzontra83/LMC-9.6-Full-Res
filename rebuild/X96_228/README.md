# X96_228 — dark viewfinder: one-shot centre AF sweep instead of continuous-video hunting

Owner: "still not perfect" (log 82f03941, X96_227, tele in the dark, no taps).
Base is X96_227 (`../history/X96_227.md`: 225 AF + dark mode waits for a running tap scan). Native lib identical to 219.

## What the log showed

Dark mode (X96_136) used continuous-video AF. In this light (ISO 12800, 60–80 ms) it hunted for 2–15 s every time
(PASSIVE_SCAN from 764.9 to 780.5 s; 790.5 s to the end), and the 10 s hold expiry restarted that hunt again and
again, even though the scene had not changed. GCam's tap (AF AUTO + one AF_TRIGGER START) locked in 1.15–1.45 s in
the same kind of light (log 2ff223ea).

## Change (vf_gen.py, class X96V)

Dark mode now does what a tap does, on the centre 30 % region:

- **Sweep (m 3)**: on dark entry and on refocus, one capture with AF_MODE AUTO + AF_TRIGGER START goes through
  GCam's own capture wrapper (`Lpmw.f`, same session, callback and handler as the repeating request); the repeating
  request then goes back to trigger IDLE (`tg228`). The sweep ends on FOCUSED_LOCKED / NOT_FOCUSED_LOCKED (after an
  ACTIVE_SCAN was seen, or 800 ms after the trigger) or after 3 s, then **hold** (m 2: lens stays, AE lock 4 s, as
  before).
- **Tap focus kept**: dark entry right after a locked tap goes straight to hold, with no sweep and no timed refocus.
- **Refocus only when needed**: focused hold lasts 30 s (was 10 s followed by a hunt), not-focused 10 s, and it ends
  sooner when exposure × ISO (AE unlocked) changes more than 2× from the hold start (scene change). A tap is still
  GCam's own AF.
- Off: `x96_sweep228_off.txt` (227 behaviour: continuous-video, 10 s hold).

## Tests

- `tyck.py` / `refck.py classes5_228.dex`: 206 methods, 0 problems (the build script runs both).
- `test_228.py`: 24 checks — dark entry fires one sweep; off marker = 227; tap-locked entry keeps the tap focus;
  227 tap wait; scan seen / locked / not focused / stale lock / timeout; hold 15 s kept, 31 s refocus, not-focused
  11 s refocus, tap-kept never; brightness ×2.7 / ×8.5 refocus, ×0.64 kept, AE locked no check; dark off during the
  sweep; ov AF mode per state; `tg228` sends build(trigger 1) → capture → trigger 0 → re-send, and nothing without a
  repeating request.
- test_227 (10), test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200, test_201,
  test_bento191, test_pace199, test_zsl186 pass.

## Build

```
python3 patch227.py vf_gen.py          # from the 225 vf_gen.py (1fa88d9c…) -> 83e3d420…
python3 patch228.py vf_gen.py          # -> a1694110…; helper_gen.py unchanged (b713f579…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_228.dex
python3 sysz_run.py build_x96_228.py rebuilt_174.apk XENIUS_X96_228_UNSIGNED.apk
```

classes5_228.dex 995b83f3…, APK 3ffff55f19858d8c1ea1c9da13978652371ff94602fdb03bcddaa09b8991f0e3 (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
