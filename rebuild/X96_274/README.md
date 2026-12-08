# X96_274 — no 4 s wait per stand-in frame

Base: X96_273 (`../history/X96_273.md`).

## Device result of 273 (owner 09:29, log `9b0f41de`)

- **No crash.** At 09:27:39 the first shot of a new process failed: the previous process had been killed for
  LOW_MEMORY. It was the tele (camera 5), viewfinder ISO 1928, GR3 with forced Bento. 272's retry failed ("Session
  has been closed"), and `X96_273 50 MP stand-in built` was logged.
- **The app froze for about 20 s.** Each of GCam's next frame requests waited the full 4 s (39.8, 43.9, 48.0, 52.1,
  56.1), and the owner left for the gallery.
- **The saved picture is magenta with blotches.** Probable cause: in GR ZSL, Bento is forced, so GCam plans one frame
  as a 16x-shorter "ultrashort" frame and boosts it. A stand-in has the same exposure as the other frames, so the
  boost clips it, and clipped areas turn magenta after white balance (as in 195/196). This is not verified; the
  makernote of that shot would confirm it.

## Change (`patch274.py`)

- Once the shot's stand-in exists (`X96SB273`), `next150` returns at once when no 50 MP frame is ready, instead of
  waiting 4 s.
- A 50 MP frame that is already queued is still taken.
- Normal shots never have `X96SB273` set.

## Build

```
python3 patch274.py helper_gen.py      # d74253951179 -> 9a5e9f232969
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_274.dex    # a50d9ec0b8d5
python3 sysz_run.py build_x96_274.py rebuilt_174.apk XENIUS_X96_274_UNSIGNED.apk   # dd89aab55772…
```
