# X96_423 — cleanup of fixes made obsolete by the 2026-12-18 measurements

Parent: X96_422 unsigned APK `a0d7ec61…` (classes5 `380ec9ae…`). Output: APK `bc08044d…`, classes5 `8886f36f…`
(full hashes in `SHA256SUMS.txt`). Only `classes5.dex` changes, two methods: `Lacquire;->flag154` and `LX96V;->pv`.

```sh
python3 build423.py XENIUS_X96_422_UNSIGNED.apk XENIUS_X96_423_UNSIGNED.apk
unzip -p XENIUS_X96_423_UNSIGNED.apk classes5.dex > c5.dex && python3 verify423.py c5.dex
```

No bytecode is deleted. Each obsolete feature is pinned to its "off" state, so what remains is exactly the 422 code
already exercised with the corresponding off / absent marker. `flag154` (the marker reader) answers these names
itself, before the per-process cache and the file check:

| Pinned | Marker | What it was | Why it goes |
|---|---|---|---|
| off | `x96_hlclip382_off`, `x96_hlrgb382_off` | 382 clipped cells neutral + pink check | speckled / blue highlights on tele / 200 mm; correct white level (16000) does the job (tested 23:49 / 23:55) |
| off | `x96_smart400_off` | 400 Smart AF diagnostic | observe-only, ran on every main viewfinder frame; Smart AF is removed |
| off | `x96_teleiso367_off` | 367 tele HDR+e low light ISO max 800, shutter kept | made frames darker for GCam to push; the tele 50 MP ceiling is 3200, DCG 6400 |
| off | `x96_telenoise367_off` | 367 tele GR1 HDR+e noise ×0.75 | hand multiplier from before the gain measurements |
| never on | `x96_ray212_on`, `x96_tele_gain_on206`, `x96_hdrenoise243_on`, `x96_noiseiso267_on`, `x96_long314_on`, `x96_wd324_on`, `x96_hlev332_on`, `x96_lamp333_on`, `x96_dcgstretch374_on`, `x96_rawprobe390_on` | dead opt-in experiments (212 ISO 800, 206 tele gain, 243 / 267 noise cuts, 314 long HDR+e, 324 old watchdog, 332 / 333 lamp AE, 374 stretch, 390 RAW probe) | off by default, premises disproven or superseded |

`pv` (DCG still requests): the 350 / 379 low-light Sabre brightness step per lens (main 4, tele / 200 mm 12, 379 off 8)
is 0, so every lens gets +0/16 (GCam's own value). These were workarounds for dark DCG night shots before 422.

Not changed on purpose: **209** (moves ISO above the cap into a longer shutter at the same exposure, i.e. more light;
its main cap 1600 is the real 50 MP ceiling, and removing it would bring back the 421 main regression).
Already absent from the code: 154 noise cut, 361, 403; 390 / 391 GCam-first are hard-wired off.

Host checks: reproducible, every other method identical to 422, tyck / outsck / dexlayck / refck 0 problems,
`verify423.py` interprets `flag154` for all 15 pinned markers and 9 that must still read their file: all pass.

Owner: the marker files for these features no longer do anything; `x96_hlclip382_off.txt` can be deleted.
Keep the LMC tele / 200 mm white level at 16000.
