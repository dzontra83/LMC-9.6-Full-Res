# X9U_003 — OPPO Find X9 Ultra: Jacob's working key recipe on our burst

Exact parent: **X96_357** (`780880d3…3bf3`). Only `classes5.dex` changes. X9U only.

X9U_002 test (14 Dec 09:23–09:24): frame sizes right (role map), 50 MP frames reached GCam, but no thumbnail and no
JPEG. Comparing with Jacob's working Oppo port (`XENIUS_X96_OPPO_RING`, our older X96 code + his Oppo changes; not
committed) showed two differences in how the camera is driven:

1. His **burst** request (STILL_CAPTURE template) sets **both** `com.oplus.engineercamera.agingtest.mode.select`
   (`int[]{mode}`) and `com.qti.sensorbps.mode_index` (Integer); we only set the second → X9U_003 sets both.
2. He leaves **GCam's own still requests untouched**. His `X96_OPPO still sensor-mode id=…` log line is printed by the
   burst request, not by GCam's request; the X9U_001 handoff misread it and X9U_002 put the full-res mode on GCam's
   intent-2 requests → X9U_003 removes that.

Kept from X9U_002: role map on `X96SM` (static metadata: main 8160×6128, UW 8192×6144, teles 8160×6144), VF-policy
ISO caps 3200 → 12800, X96_209 caps off; from X9U_001: role map for X96ID / X96CAM, 50 MP reader size, no vivo keys,
plan ISO 12800; from X96_357: noise-model cuts off.

Not taken from Jacob's build: the "SKIP GCam slot" rule. In his code it only stops waiting (70 ms instead of
seconds) once the burst's last 50 MP frame was handed out, and lowers his own frame counter (used by his UI ring).
GCam's planned frame count cannot be lowered after the plan, so the slot still gets GCam's original 12 MP frame —
the same outcome as ours, only faster. It needs his last-frame tracking (begin150 / sel150 / clear150); a port is a
separate change.

Mode mapping (real camera id → mode): 2 → 13 (main), 3 → 5 (UW), 4 → 8 (70 mm), 5 → 25 (230 mm).
Test in **GR3** first (Jacob's port forces GR3). Log: `X9U_003 full-res agingtest.mode.select + com.qti.sensorbps.mode_index=N camera C`,
`X9U_003 static metadata role N`; `X96 gcam still request …` lines no longer carry a mode.

`python3 build_x9u_003.py XENIUS_X96_357_UNSIGNED.apk XENIUS_X9U_003_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); other methods equal; disassembly of the burst block read.
- classes5 SHA256 `22ab29a04fecfd75c34457dbcde748dcc800bb11a8170beb19d4d93856192722`
- APK SHA256 `e7990c1fdd8728c9dc93ceb1e97f957a362947e3d45dfb6e1eb9ef224370a3ce`
