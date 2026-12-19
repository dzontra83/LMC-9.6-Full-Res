# X96_426 — LMC profile 2 = DCG (12 MP), with a matching config

Parent: X96_425 unsigned APK `77677671…` (classes5 `45764d7c…`). Output: APK `e0d0eb94…`, classes5 `83c6290f…`
(full hashes in `SHA256SUMS.txt`). App change: `Lacquire;->pf()` and the two Experimental menu handlers.
Config: [`configs/LMC_9.6_FullRes_DCG_P2_JOqZ.xml`](../../configs/LMC_9.6_FullRes_DCG_P2_JOqZ.xml).

## App

`pf()` reads the 50 MP button (`pref_capture_resolution == '1'`). 426 checks `pref_lib_profile_selection_key` first:
`'1'` (the 2nd profile) → 12 MP, unless `x96_p2dcg426_off.txt`. Xenius latches the resolution (X96RES) when GCam builds
its static metadata, and `chk()` (from `onSharedPreferenceChanged`) restarts the camera when `pf()` no longer matches —
the same path the 50 MP button uses. Picking P2 restarts into 12 MP; going back to P1 restarts into whatever the
50 MP button says (the button keeps its own state). P3–P6 follow the button as before.

Experimental menu, 7th checkbox **"P2 (DCG) follows the 50 MP button (426 off)"**.

The 378 motion rules key on GCam's ZSL frame count 1–5 (not on the profile); the new P2 uses 25, so they stay off.

## Config (`LMC_9.6_FullRes_DCG_P2_JOqZ.xml`)

The owner's `LMC 9.6 FullRes JOqZ.xml` with profile 2 replaced by profile 1 of `LMC 9.6 DCG JOqZ.xml`; profile 1 and
every global key untouched (checked key by key). LMC stores profile 2 as `<key>_p2` and per-lens `<key>_p2_<lens>`.

- 29 profile-2 values changed and 43 added: ZSL / HDR+ frames 25, noise model coefficient 0.01, black level 8 /
  1024.0 per channel, white level 8712 (lens 2) / 16383 (lens 3, 4), `vivo.control.forceSensorMode` custom key
  (17 / 23 / 19 / 19), sharpness, saturation / CCT offsets, JPEG quality.
- Profile-2 noise-model offset / scale entries that the DCG config does not have are set to 1.0.
- Profile 2 renamed "DCG" (was "Motion profile").

## Host checks (2026-12-19)

Reproducible. Every other method identical to 425. tyck / outsck / dexlayck / refck: 0 problems. `verify426.py`
simulates `pf()` for 7 profile / button / switch states and checks the 7-item menu.

## Test on the phone

Import the config, select P2 (DCG): the camera restarts, the log shows `X96_076 Resolution toggled … restarting`,
then 12 MP sessions. Back to P1: 50 MP again (if the button is on).
