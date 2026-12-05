# X96_229 — stock GCam AF on the tele in the dark

Owner: "Still shit, I had to tap 2 times to focus, can we do stock like AF for tele on the Dark, without any changes"
(log 1d12ac72, X96_228). Base is X96_227 (`../history/X96_227.md`); 228's centre sweep is dropped
(`../history/X96_228.md`). Native lib identical to 219.

## Change (vf_gen.py, class X96V, `sm` dark gate)

On the tele (camera 5) the X96_136 dark mode never starts: no AF mode, AF / AE region or AE-lock overrides and no
re-sent requests, so the viewfinder runs GCam's own continuous-picture AF and tap AF only. The `AF_VF` log lines stay,
for comparison. Main and UW keep 227's dark mode. `x96_tele_dark229_on.txt` turns dark mode back on for the tele.

Other AF code on the tele: the X96_152 bright-scene AF experiment is already off there (log: "AF experiment=PICTURE/
original (marker or other camera)"); X96_208 locks focus only during a capture burst, at the viewfinder's focus
(`x96_tele_aflock208_off.txt` turns that off too).

## Tests

- `tyck.py` / `refck.py classes5_229.dex`: 205 methods, 0 problems (the build script runs both).
- `test_229.py`: 14 checks — the 227 tap-wait checks on the main camera, tele in the dark stays m 0 (with and without
  a locked tap), the on marker restores dark mode on the tele, UW unchanged.
- test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200, test_201, test_bento191,
  test_pace199, test_zsl186 pass.

## Build

```
python3 patch227.py vf_gen.py          # from the 225 vf_gen.py (1fa88d9c…) -> 83e3d420…
python3 patch229.py vf_gen.py          # -> 965b2886…; helper_gen.py unchanged (b713f579…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_229.dex
python3 sysz_run.py build_x96_229.py rebuilt_174.apk XENIUS_X96_229_UNSIGNED.apk
```

classes5_229.dex e2ae4217…, APK 2e14f37079919ee38ecad1fd57ba3e3e994b2b71b9ae3ab4aa5efb2eb1a1b2b1 (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
