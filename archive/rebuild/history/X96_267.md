# X96_267 — ZSL noise profile follows the frame's ISO (default on)

Base: X96_266 (`../history/X96_266.md`). Owner 22:35: on by default; `Download/x96_noiseiso267_off.txt` turns it off.

## Why

Over two series (266 logs + RAW dumps), the noise profile GCam gets in ZSL turned out to be the viewfinder frame's.
That profile is accurate at the viewfinder ISO: at ISO ~200 it says S 0.25 DN, and we measured 0.21. But our 50 MP
frame is often shot at another ISO: the 254 ISO-for-shutter swap, the 209 cap, or a manual ISO. The measured noise
behaves as S ∝ ISO and O ∝ ISO².

| Frame ISO | 100 | 200 | 400 | 800 | 1600 |
|---|---|---|---|---|---|
| Measured S (DN) | 0.11 | 0.21 | 0.42 | 0.85 | 1.80 |
| Stock S GCam got (viewfinder ~ISO 216) | 0.22 | 0.25 | 0.23 | 0.22 | 0.22 |

## Change (`patch267.py`)

- `nzw267(D w, I sq)D` multiplies a noise weight by r (for S) or r² (for O).
- r = max(frame ISO X96ZISO, 100) / max(viewfinder ISO at the shot X96SVISO212, else X96VISO, 100), clamped to
  0.25–4.
- When frame ISO = viewfinder ISO, r = 1, so it's identical to 266.
- It applies in the **ZSL** branches only:
  - the 154 multipliers (×0.38 / ×0.22) stay on top;
  - the 211 dark-ZSL stock branch now goes through the same loop with weight 1.0.
- HDR+e is unchanged, since GCam's own plan sets the ISO on both sides there.
- Logged once per shot: `X96_267 ZSL noise profile follows the frame ISO: S x… O x… (frame ISO … / viewfinder ISO …)`.
- The 266 line still shows the unscaled stock profile.

Expected effect: in main-camera ZSL shots with the swap (lower ISO, longer shutter), GCam is told less noise, so its
merge is stricter (less smearing, maybe a little more noise). In capped or high-ISO frames it is told more noise.

## Build

```
python3 patch267.py helper_gen.py      # expects the X96_266 helper_gen.py (992e7793a201) -> 886f934d8f82
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_267.dex    # 114c14b69c5f
python3 sysz_run.py build_x96_267.py rebuilt_174.apk XENIUS_X96_267_UNSIGNED.apk   # 15639671048d…
```
