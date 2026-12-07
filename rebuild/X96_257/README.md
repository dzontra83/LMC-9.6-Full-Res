# X96_257 — 50 MP warm-up after the camera opens (first-shot freeze)

Base: X96_256 (`../history/X96_256.md`). Owner 16:40: "Sometimes it happens on opening the app, first picture fails,
and crashes". Owner 16:46: "Check them first and do number 1".

## The failure (log z27, also z8)

First 50 MP shot after a fresh start (z27: tele GR1, 4.3 s after the session was configured, 1/15 s ISO 959; z8: main,
1/10 s ISO 1600): no 50 MP frame arrives and the viewfinder stops too (last viewfinder result 0.1 s after the press).
After ~7 s the camera reports GCam's own still request as failed (`X96 failed | reason=0 captured=false`) and GCam
closes. After reopening everything works. In all logs: 2 of ~100 first shots after opening, both the first after a
fresh start, both with a long exposure (many other first shots with the same exposures worked).

## Change (helper only, `patch257.py`)

`warm257()` runs on GCam's viewfinder ZSL result (after the `X96 zsl exposure` line). In 50 MP mode, with a rear 50 MP
session and reader, on the session's 3rd viewfinder result (~0.75 s after it starts), with no burst in progress and no
`Download/x96_warm257_off.txt`, it sends ONE still request: TEMPLATE_STILL_CAPTURE, the same vivo keys as the burst
(and extLensInfo on camera 9), AE as the template, only the 50 MP reader as target, no callback. The camera does its
first full-size switch before the first shot; the frame arrives with no active burst and is dropped
(`X96_150 DROP image without active reader/burst`). Once per camera session. Log:
`X96_257 50 MP warm-up capture sent (once per camera session; the frame is dropped)`.

Not testable here: the freeze is the phone's camera service and happened twice in ~100 opens. If the warm-up itself
freezes, it happens while no GCam request is waiting. A brief viewfinder hitch at open is possible.

## Tests

`test_257.py` 8/8 (Dalvik interpreter: 3rd result, template 2, only the 50 MP reader, vivo keys, no callback, once per
session, again after reopen, off marker, burst in progress, 12 MP mode, front camera, camera 9 extLensInfo);
209 / 237 / 241 / 243 / 245 / 255 pass; `tyck` / `refck` 212 methods, 0 problems.

## Owner check of 256 (16:36–16:38, GR1, bright-area NR on: 3 shots, off: 3 shots)

The bright surfaces in those shots (remote, wall, shelf) sit at luma ~90–110 in the final image; the 256 rule starts
at 96 and is at half strength only from 192, so it barely acted there (grain 2.13 / 3.17 on vs 2.05 / 2.77 off;
framing differs, so texture can't be compared spot for spot). Option: start the fade lower (e.g. 64 → 160).

## Build

- `python3 patch257.py helper_gen.py` (256 `c5f1b9a8ad7f…` → `c2e157a05956…`),
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_257.dex` → `ee71e0033fd3…`.
- libx96cfa187 `0bb3477c8593…`, libtbin `03d68ab9c6f3…` (as 256).
- `python3 sysz_run.py build_x96_257.py rebuilt_174.apk XENIUS_X96_257_UNSIGNED.apk`
  → SHA-256 079603c5810e9c21638d7f614c31e652d9c5ee970c8641ca4c419524fcaa16ba (unsigned).
