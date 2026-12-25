# X96_480 — 85 mm in very little light: GCam's own exposure again

Parent **X96_479**. Owner, 25 Dec 15:16: "make the 85 comply to gcam request then".

**Why:** towels photo of 25 Dec 14:46:49 (GR1, 85 mm) with black and white patches; the rule of 477 was my first suspect. **It was not the cause**: see X96_481 (our own highlight stretch). The fast merge of 478 / 479 is not the cause either. **Superseded:** the rule is back in X96_482.

**Change:** `X96Tele477` is gone. The EV method is that of 476, instruction by instruction: above a viewfinder light of 1e11 the 85 mm offset goes back from -0.3 to 0 (reached at 2.5e11), so in the dark GCam decides. Below that nothing changes (-0.3 indoors, daylight as it was).
GCam's plan for shutter and ISO is kept as since 475; lamps still get darker frames (469 / 470). Dim 85 mm photos can be 0.4 to 0.6 EV brighter than on the 35 mm again (hole punch, 477).

```sh
python3 build480.py XENIUS_X96_479_UNSIGNED.apk XENIUS_X96_480_UNSIGNED.apk apktool.jar
```
Reproducible (built twice), only classes5 differs. outsck / dexlayck / refck 0, tyck = the 3 old notes. Not checked: a real phone.
