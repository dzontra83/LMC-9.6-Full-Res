# X96_430 — lens switch without killing the app (opt-in `x96_lens430_on.txt`)

Parent X96_429 (`b3e827af…`). Output `a5106c80…`. classes5 unchanged.

## Why (x96 + logcat, 2026-12-19 19:11–19:13)
LMC's lens button (`AuxButtonsLayout$1.onRestart`, classes4): `hdr_processing != 0` -> toast, tap dropped; else
`Thread.sleep(500)`, relaunch CameraActivity, `System.exit(0)`. Every switch is an app restart, and it must wait for
processing because the exit would kill GCam's ProcessingService. Measured: P1 50 MP processing 6.9–14.6 s, P2 DCG
2.0–3.5 s, 8 taps lost; tap -> restart 0.50 s, restart -> camera open 0.70–0.75 s, configure 0.09–0.30 s.
MSL R265 (Chunsuke) has `pref_lens_restart_mode_key` -> `CameraActivity.ReInit()`: super onPause / onStop, onStart /
onResume on the running activity, after clearing GCam's cached back-camera selection (`Lhco;->g`, made static in MSL).

## What
- classes4 `onRestart` rewritten in place (same 58 units, existing ids/strings): reflection call to
  `camera_fast_restart.onRestart()` in the new classes7.dex (`mkfast430.py`).
- Marker absent: LMC's original code (re-implemented 1:1 in `legacy()`).
- Marker present: activity = `AuxButtonsLayout.GetInstance.getContext()` unwrapped; `Lhco` instance found by a
  bounded breadth-first walk over instance fields (GCam / app classes, max 6000 objects) and `g` set false; then
  Activity onPause / onStop / onStart / onResume by reflection (virtual: CameraActivity's onStop / onStart incl. the
  Xenius exit / resume hooks). No processing check. Any exception -> logged -> original restart.
- Log: `X96_430 lens soft switch (no app restart): processing=<hdr_processing> hco=<n> … <ms> ms`.

## Host checks
classes7: tyck / outsck / dexlayck / refck 0. classes4: every other method identical; tyck shows the parent's 5
pre-existing LutHelper / NoiseModelData findings, nothing new; outsck / dexlayck / refck 0.

## Phone test
Create empty `Download/x96_lens430_on.txt`, restart the app. Switch idle, then right after a 50 MP shot (before the
thumbnail finishes), then after a DCG shot. Check: the new lens really opens (focal length / AF / framing), the
previous photo still saves, the per-lens settings follow (P1 / P2), no crash. Send x96.txt (+ logcat dump).
