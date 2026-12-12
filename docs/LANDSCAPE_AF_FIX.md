# Landscape autofocus fix — vivo X300 Ultra, 50 MP (SOLVED in X96_323)

**Status:** fixed in **X96_323** (2026-12-11). Owner test: *"perfect now, not a single spike"*.
Applies to every third-party app that opens the X300 Ultra's 50 MP streams with vivo's vendor keys
(this GCam port, RawR, Ray).

## Symptom
With `key40 = 1` (vivo-camera classification, needed for full-size streams), the main camera's preview autofocus kept
rescanning ("spiking"): sharp → blur → sharp, focus parking near infinity, mostly with the phone held **sideways**.
Portrait looked fine. Same in GCam, RawR and Ray on the X300 Ultra; not on the OPPO Find X9 Ultra (Ray).

## Cause
The vivo key set third-party apps send was copied (RawR probe) from vivo's stock camera running its
**Pro / Landscape ("scenery pro") ProRAW** session. Two of those keys tell the camera system it is in
**Landscape mode**, so it runs Landscape-mode AF instead of Photo AF:

| Key | Sent before | Stock **Photo** mode | Fix |
|---|---|---|---|
| `vivo.control.scenery.subfunction` | 5 | **not sent** | leave it out |
| `vivo.control.session.uiSwitch_state` | 2 | **0** | send 0 |

Evidence in VivoCamera.apk (`c5/h.m` builds the session keys):
- `scenerySubFunction = 5` is set only by the Landscape module's high-res path (`yb/l.c6`) and the AI agent; the key is
  sent only when it is 5. Photo leaves it 0 → never sent.
- `mUiSwitchState` is a bit mask that starts at 0 and is changed only by video modules (`ld/g`, `pa/k`); `c5/h.m`
  always sends it → Photo sends 0.

## The fix (what 323 does)
In the **session parameters** and every **repeating preview request**:
- do **not** set `vivo.control.scenery.subfunction`;
- set `vivo.control.session.uiSwitch_state = 0` (int32).

Everything else stays: `key40 = 1`, `ai_highresolution = 1`, `ultra_highresolution = 0`, `is_ProRaw_on = 2`,
`echo.mode = 2` (Photo uses 2 as well). Our low-light preview AF logic (136/152/227) stays — removing it made AF worse.
Full-size 50 MP capture still works (log 96e0b382: 40 RAW50 frames 8192×6144, JPEGs saved).
**The 50 MP still request MUST keep `scenery.subfunction = 5` and `uiSwitch_state = 2`.** Tested in X96_325
(log d3305020): with Photo values on the still request the HAL never answered — no frames, no errors, preview froze,
3 of 3 shots lost. The Photo values belong only in the session parameters and the repeating preview request.
(Ed confirmed the same in RawR, 2026-12-12: session + request scope with uiSwitch 0 and no subfunction → no capture.)

## How it was found (A/B on device, 2026-12-11)
| Build / switch | Change | Result |
|---|---|---|
| 316 | `advance_fullsize = 1` (stock 50 MP preview key) | no change |
| 318 | preview `android.jpeg.orientation` from the accelerometer, re-sent on rotation (stock does this) | worked as built, no change |
| 319 | `vivo.control.gyroID` (stock sends on every session) | tag does not exist in this HAL |
| dumpsys | stock vs GCam (`dumpsys media.camera -m 3a`) | stock: Photo AF steady; ours: AF restarts; stock uses logical camera 2 |
| 321 | stock-like AF (our AF logic off) | much worse |
| **320** | **no `scenery.subfunction`** | **best so far, one spike** |
| 320 + 321 | | spiky |
| **320 + 322** | **+ `uiSwitch_state = 0`** | **perfect, no spikes** |
| 323 | 320 + 322 permanent, test switches removed | current |
Key log evidence (318, log fb9b82c9): at the same darkness (ISO 4551, 60 ms) portrait preview stayed PASSIVE_FOCUSED on
137/139 frames while landscape went to PASSIVE_SCAN hundreds of times — the HAL's own AF was orientation-dependent in
Landscape mode.

## For RawR / Ray
RawR: in `app/src/main/cpp/camera/profiles/vivo_x300_ultra.json`, session + preview (repeating) requests: no
`vivo.control.scenery.subfunction`, `vivo.control.session.uiSwitch_state = 0`. **Still request: keep
`scenery.subfunction = 5` and `uiSwitch_state = 2`** (Still scope), otherwise nothing is captured.
Camera2 (Java):
```java
CaptureRequest.Key<Integer> UI_SWITCH =
    new CaptureRequest.Key<>("vivo.control.session.uiSwitch_state", Integer.class);
builder.set(UI_SWITCH, 0);   // session parameters builder AND repeating preview builder
// do NOT set "vivo.control.scenery.subfunction" in session/preview; still request: subfunction 5 + uiSwitch_state 2
```

## Files
- Build: [`rebuild/X96_323/README323.md`](../rebuild/X96_323/README323.md) (hashes, exact checks), test builds 316–322 in
  `rebuild/X96_316` … `X96_322`.
- Stock-camera analysis: [`VIVO_CAMERA_KEYS_2026-12-11.md`](VIVO_CAMERA_KEYS_2026-12-11.md).
- Handoff: [`X96_323_HANDOFF.md`](X96_323_HANDOFF.md).
