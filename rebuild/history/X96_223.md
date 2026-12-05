# X96_223 rev 2 — 222 + shots in a row keep the previous shot's frames + tele HDR+e burst to the plan

Owner (16:22): "Do both, but carefully" (log 4567e270). Base is X96_222. Native lib identical to 219.

## 1. Shots in a row (X96_223 KEEP / PREV)

What happened in log 4567e270 (four GR1 ZSL shots in a row): GCam asks for a shot's frames as it works through them.
While it was still merging shot 2, shot 3's last requests (its Bento ultrashort slot and the post-shutter slot)
came after shot 4 had started. BEGIN of shot 4 closed shot 3's unused 50 MP frames, so those requests took shot 4's
frames: shot 3 got frames from the wrong moment, and shot 4 then waited 3 s per missing frame (4 × 4 s).

Now:

- **begin150 → keep223()**: the previous kept set is closed first. Then up to 3 of the ending shot's unused frames
  (its Bento ultrashort frame if not given yet + its 2 oldest regular frames) move to a "previous" store, together
  with that shot's ultra set, ultra-given flag, fire time and start time. The rest are closed as before.
  Log: `X96_223 KEEP n unused 50 MP frame(s) of the previous shot for its late requests`.
- **next150 → cls223(original)**: a request belongs to the previous shot when GCam's original (12 MP) timestamp is
  older than the new shot's start by more than 3.5 s, or older than the midpoint between the two starts. It is then
  served from the previous store only (`X96_223 PREV …`): the ultra frame for its post-shutter slot, else its oldest
  regular frame. If none is left, the original 12 MP frame is kept at once (no 3 s wait). The new shot's frames are
  never touched.
- Start time = `SystemClock.elapsedRealtimeNanos()` (the camera clock is REALTIME, the same clock as the frame
  timestamps). Any other reset (session change, leaving the app) closes the previous store.
- `x96_keep223_off.txt` = 222 behaviour (nothing kept).

Limits: shots fired less than ~3.5 s apart can still mix if a late request is newer than the midpoint. The kept frames
(max 3) use 3 of the 32 50 MP reader buffers until the next shot starts.

## 2. Tele HDR+e burst

Tele HDR+e has no short/long pair ("BRACKET fallback"), so the X96_157 TRIM was skipped and a 30-frame plan kept the
28-frame burst (2 × 3 s waits). Now TRIM also runs without a pair when the plan is above 25 (26–30 → plan + 2, max 32).
Plans up to 25 without a pair keep the old 28 burst.

## Rev 2 (crash fix)

Rev 1 crashed at start: `VerifyError … keep223() [0x4B] / prevTakeInner223(prw) [0x84]: 'this' argument 'Reference
java.lang.Object' not instance of ConcurrentHashMap`. The ultra-set register was cast to ConcurrentHashMap only on its
non-null path; at the merge ART types it as Object and rejects the later `containsKey` call. Rev 2 casts before the
null test (a null passes check-cast). New `refck.py` checks reference classes through merges (tyck.py does not):
it reports exactly these two offsets on rev 1 and 0 problems on rev 2 and on 191 / 217 / 221 / 222.

## Tests

- `tyck.py classes5_223.dex`: 202 methods, 0 problems; `refck.py classes5_223.dex`: 202 methods, 0 problems.
- `test_223.py classes5_223.dex` (interpreter in `t223_base.py`): 31 checks, including the shot 3 → 4 timestamps from
  log 4567e270. test_222, test_200, test_201, test_219 and test_zsl186 pass too.
- TRIM checked in the disassembly: no pair + plan 30 → paced 12 (32); no pair + plan ≤ 25 → unchanged.

## Build

```
python3 patch223.py helper_gen.py      # from the 222 helper (851b9126…) -> d89e961b…
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_223.dex
python3 sysz_run.py build_x96_223.py rebuilt_174.apk XENIUS_X96_223_UNSIGNED.apk
```

classes5_223.dex 514e9152…, APK (rev 2) ac74b3e73d5f90797078022708375ad39272e3d2f11a02826e0ab4308e22993d (unsigned). Rev 1 (eac22846…) crashes: do not use.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
