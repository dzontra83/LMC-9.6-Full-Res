# X96_341 — first 50 MP HDR+e burst after an app start: 6 at once, rest paced

Parent: exact X96_340 (`b15e0ff4…cabee`). Only `classes5.dex` changes (`acquire.fire150` + marker string).

| | SHA256 |
|---|---|
| APK (unsigned) | `202f90ff5d21f07f8f887aae6dd5dbc2145145ff5a25381b3b5fa7104e9fc5d2` |
| classes5.dex | `6236749985b76121d1b25b0e4d4099847c68e06aa5221f3c605885c50353ce51` |

## 340 log (owner 2026-12-13 08:10)
6 app starts, 18 shots, all saved; no X96_324 STALL; first RAW 0.7–3.3 s after FIRE. The first 50 MP HDR+e burst
after a start (20 at once + paced) lost **22 of 28** frames twice (07:14, 08:07): BUFFER_LOST + CAPTURE_FAILED
reason 0 from ~2.4 s after FIRE, after ~5 delivered; 179/185 retries rescued them, first JPEG ~19 s after FIRE
(later shots 8–11 s). Later bursts: 0 or 7–11 lost. MSL's release notes describe the same HAL buffer errors during
cold native setup and avoid queuing the burst before setup is ready (idea only; no MSL code).

## What
In `fire150`, after the pace / trim / ZSL decisions: first `fire150` of the process (System property `X96C341`, set
on the first fire whatever the mode) **and** HDR+e **and** more than 6 at once → paced += at-once − 6, at once = 6.
Same requests, total, bracket/short frames (in the first group). Paced frames go one per RAW arrival (158), so about
6 are in flight. Later shots unchanged; an XML switch restarts the process and counts as cold.
Log: `X96_341 COLD first burst: at once 20 -> 6, paced +14`.

## Test
Switch XML (or cold start), first shot 50 MP HDR+e: count BUFFER_LOST / CAPTURE_FAILED and FIRE → JPEG time.
Checks: build asserts, tyck / refck / outsck / dexlayck 0 problems, disassembly read.
