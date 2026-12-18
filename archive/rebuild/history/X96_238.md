# X96_238 — manual-shutter shots use the ISO of GCam's manual frame

Base is X96_237 (`../history/X96_237.md`: no scene-light EV offset with a manual shutter). Owner 11:39: "Make number 2
fix".

## Problem

With GCam's manual shutter, GCam's capture plan can start with a short frame and then hold the manual frame:

| Log | Plan | Requested (237) |
|---|---|---|
| 5c375ed2 11:08:15 tele | 10.5 ms ISO 288, then 125 ms ISO 117 | 125 ms ISO 288 (+1.3 EV) |
| 5c375ed2 11:08:26 tele | 11.3 ms ISO 346, then 125 ms ISO 106 | 125 ms ISO 346 (+1.7 EV) |
| 3244b1ee 11:32:35 main | 9.9 ms ISO 171, then 125 ms ISO 60 | 125 ms ISO 171 (+1.5 EV) |

X96_204 takes the manual request's ISO from `X96PISO`, which is the first plan frame's ISO. Plans with one 125 ms
frame (11:32:11, 11:32:53) were already right.

## Change (helper only)

- GCam's plan-frame handler also stores `X96MISO` = the ISO of a plan frame of 100 ms or longer (the manual frame;
  X96_144 treats a shutter above 100 ms as manual). It is cleared with each new plan.
- The manual-shutter request uses `X96MISO`, else `X96PISO` as before. The `X96_147 MANUAL SS request … ISO=` line
  shows the ISO used.
- Marker `x96_manualiso238_off.txt`: first plan frame's ISO (237 behaviour).

`X96PISO` / `X96PET` keep their meaning for the other users (ZSL plan, frame metadata).

## Build

- `python3 patch238.py` on the X96_237 helper_gen.py (e81b6c89…) → def61af3…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_238.dex`; tyck / refck: 208 methods, 0 problems;
  `test_237.py classes5_238.dex` 56 checks (EV site unchanged). The new plan / request lines are checked by tyck only.
- `python3 sysz_run.py build_x96_238.py rebuilt_174.apk XENIUS_X96_238_UNSIGNED.apk`
  → SHA-256 a69325e1ac7202343bb5a7e8bbbb23fcbd00b91cf4f2c008253abd71d3b5d560 (unsigned).
