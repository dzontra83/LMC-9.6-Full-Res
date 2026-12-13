# X96_342 — wait for memory before a 50 MP burst

Parent: exact X96_341 (`202f90ff…5d2`). Only `classes5.dex` changes (`acquire.fire150` + marker string).

| | SHA256 |
|---|---|
| APK (unsigned) | `f5750175d478ae91a485e062ae2d3b372ea8c661105e3d89e8ea7cc1e021a580` |
| classes5.dex | `4bac8039a50e714888f98c35335282c194fa8ebe780548607a3a184d2229a713` |

## 341 result (owner 2026-12-13 08:17)
- Works: both cold first 50 MP HDR+e bursts lost **0** frames (was 22 of 28); cold JPEG 14.3 s (was ~19 s).
- Crash (not caused by 341): 2nd 50 MP HDR+e shot 8.6 s after the cold 1st while GCam still held its 20 frames:
  MemAvailable 3703 → **1028 MB** at the 2nd shot, `maxImages (32) has already been acquired`, 83 MB, LOW_MEMORY kill.

## What
`fire150` at `x145burstready` (before mem259 "shot"), not on the main thread: need = (at once + paced) × 96 MB +
300 MB; MemAvailable from /proc/meminfo; while short and < 15 s: sleep 250 ms. Then the burst goes as before.
Logs: `X96_342 WAIT avail=… MB need=… MB (previous shot still holds frames)`, `X96_342 OK after … ms avail=… MB`,
or `X96_342 still short after 15 s avail=… MB: sending anyway`. No change when memory is enough.

Checks: build asserts, tyck / refck / outsck / dexlayck 0 problems, later register use checked, disassembly read.
