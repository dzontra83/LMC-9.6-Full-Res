# X96 451 handoff — vivo X300 Ultra (V2562), 2026-12-22

**Current build: X96_451** (unsigned; owner signs). Owner 2026-12-22: "I think we fixed all the bugs in GCam."
Parent chain: 446c → 448b → 448d → 449 → 449c → **451** (448 and 447b were built on 447b and are superseded by 448b).

Every build reproduces byte-identically from the 446c APK (checked 2026-12-22), from the repository root:
```sh
python3 rebuild/X96_448/build448b.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_448b_UNSIGNED.apk
python3 rebuild/X96_448/build448d.py XENIUS_X96_448b_UNSIGNED.apk XENIUS_X96_448d_UNSIGNED.apk
python3 rebuild/X96_449/build449.py  XENIUS_X96_448d_UNSIGNED.apk XENIUS_X96_449_UNSIGNED.apk
python3 rebuild/X96_449/build449c.py XENIUS_X96_449_UNSIGNED.apk  XENIUS_X96_449c_UNSIGNED.apk
python3 rebuild/X96_451/build451.py  XENIUS_X96_449c_UNSIGNED.apk XENIUS_X96_451_UNSIGNED.apk
```
Hashes: `SHA256SUMS.txt` in each folder (451 APK `cf2bea89…c3f01e`). Python 3.11+, never with `-O`.

| Build | What | Status |
|---|---|---|
| 448 | (on 447b) X96_339 (DCG night ZSL 2 → 6 frames) off on tele / 200 mm | in 448b |
| **448b** | (on 446c) LMC's JPG Uncompressed always off (scale 0 = pink highlights) + 448's change | in 451 |
| 448c | 448b with the soft lens switch disabled (classes7 `camera_fast_restart.onRestart` `const/4 v0,1` → `0`) | test only: pink gone but no lens switch; owner rejected |
| **448d** | GCam's static metadata built per lens with that lens's LMC state | **the pink fix**; owner: "Now ok" |
| 449 / 449b | zoom chain UW ↔ main ↔ tele; b: pinch-out read from the finger span | superseded by 449c |
| **449c** | zoom re-set only when GCam put the lens back to 1.0x; LMC swipe menus ignore two fingers | in 451; owner: "Works good now" (but "a gimmick") |
| 449d, 450–450d | characteristics probe; in-sensor zoom tests | dead end, see [`research/x300u_isz_450`](../research/x300u_isz_450/README.md) |
| **451** | 449c + onStop reason logging | **current** |

## 448b — LMC JPG Uncompressed off
LMC's switch patches GCam's `ConfigureCompression` to scale 0, which turns highlights pink (447 handoff § JPEG). 448b
sets every `pref_jpg_quality_key` variant (plain, `_2`…`_5`, `_front`, `_p2…`) to `0` in `acquire.pf()` and restarts
the camera app once if one was on (the patch is one-way in memory). Off: `x96_jpg448b_off.txt`. JPEG quality and
4:4:4 come from LMC HEX Manual (447 handoff: scale 1 `35008052` at `0x554C4F0`, 4:4:4 `2004000F` at `0x5DE3938`).

448's part: the two GcamCapture crashes on 2026-12-21 (tele DCG night ZSL with 339's 6 frames, SEGV_ACCERR in
`MeasureMeanSignalLevelNormalized`) → tele (5) and 200 mm (9) use GCam's own frame count. On again:
`x96_tele339_on.txt`; 339 off everywhere: `x96_dcgzsl339_off.txt`. No tele crash reported since.

## 448d — pink after a lens switch (cause and fix)
Pink highlights persisted with identical HEX lists per lens until the HEX patch was toggled. Cause: GCam builds the
static metadata of **all** cameras once at app start (`tbt.x`, the `sensor` hooks in `acquire.apply`); LMC's
`UpdateGawbData` there reads white level, the Google AWB table and GR/GB through `LensValue.GetCurrentLens()`, i.e. the
lens the app **started** on. The soft lens switch (430–442) never restarts the app, so after a switch the new lens used
the start lens's white level / AWB data. Fix: the pnu `sensor` hook sets `LensValue.suffix_back` (reflection) to the
lens being built (3 `''`, 4 `_2`, 5 `_3`, 9 `_4`), the StaticMetadata hook restores it (saved in System property
`X96SB448D`). Log `X96_448d static metadata for camera N built with LMC lens suffix '…'`. Off: `x96_sm448d_off.txt`.

## 449c — zoom chain (on by default; owner calls it a gimmick)
`acquire.apply` `open` calls `x96zoom.start()` (new `classes8.dex`, `Lx96zoom;`, made with `tools/dex/xasm.py`). A
poller finds GCam's zoom controller (`nvu`) and pinch detector (`nsn.d`) by a bounded walk from the activity, then every
50 ms: UW zoom ≥ 2.50 → main at zoom / 2.50; main ≥ 2.43 → tele at zoom / 2.43; main / tele at 1.0x with the finger span
shrinking 15 % (pinch out), or the slider held at its left end 0.6 s → one lens down (UW 2.40×, main 2.35×).
200 mm and front: nothing. The switch is LMC's own lens button path, 1.5 s apart. Off: `x96_zoom449_off.txt`.
`classes4.dex`: `ModeButton.onTouch` / `OptionsButton.onTouch` send a second finger (POINTER_DOWN) to the UP/CANCEL
reset, so a pinch no longer opens LMC's swipe menus. Not logical-camera zoom: each step is a lens switch with a short
glitch. Open: owner to choose off by default or removal.

## 451 — onStop reason logging
Before `activity onStop (X96_326)`: `X96_451 stop: finishing= changingConfig= configMask= focus= multiWindow=
destroyed= keyguard= task= taskRoot=`. Diagnostic for the "app exits instantly" report. One capture:
`finishing=false changingConfig=false configMask=0x0 focus=false keyguard=false taskRoot=true` → not GCam closing
itself; something else took the window. Not caught again; if it returns, right after it run
`su -c "logcat -d -b events | grep -B4 -A14 -iE '(wm_pause_activity|wm_stop_activity|wm_finish_activity|wm_destroy_activity|am_kill|am_proc_died).*snapcam' | tail -250"`.
The logging can be dropped in a clean build (452 = 449c + nothing).

## Findings 2026-12-21 / 22
- **Bento (LMC):** no LMC option turns Bento off on J0qZ96x.so. HEX Manual candidates: `032AF8A4` → `E8079F1A` and
  `032A89D4` → `E8079F1A` (not tested by the owner).
- **Laser AF:** the X300 Ultra has one; whether GCam's AF uses it is not shown (dark-room test / logcat grep suggested).
- **Tele focus drift** in another user's video happens in the stock camera too: hardware (OIS / AF magnets), not X96.
- **Logcat on this phone:** vivo freezes LADB in the background (`am_app_frozen … fast_freezer`), which kills a
  `logcat` started from it; the display driver writes ~120 lines/s (`SDM … RCJsonParser`). Use `logcat -G 16M` and
  `logcat -d` right after the event, or a detached root logger (`setsid nohup logcat -f …`).
- Ideas declined: in-sensor zoom unless on the 50 MP stream (tested: not possible this way), uHDR (LMC switch), 25 MP,
  UW speed (nothing to fix, see the research note).

## Open
- 449c zoom chain: keep, off by default (`x96_zoom449_on.txt`), or remove.
- Bento HEX test for the tele DCG crash; bracketing logcat check (447 handoff, upgrade idea 1).
