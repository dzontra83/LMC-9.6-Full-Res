# X96_482 — the 85 mm rule for very little light is back

Parent **X96_481**. Owner, 25 Dec 15:52: "Yes, build with old rule please, with 481 fix".

480 took the rule of 477 (`X96Tele477`) out because it was suspected of the black and white patches. The patches came from our own highlight stretch (fixed in [481](../X96_481/READMEX96_481.md)), so the rule returns unchanged.

**The rule:** 85 mm (and 200 mm), 50 MP, normal and HDR+ Enhanced. Up to a viewfinder light of 1e11 ns x ISO the EV offset is as before (-0.3 indoors, daylight untouched); from there it goes down to -0.7 at 2e11 and stays there.
Without it dim 85 mm photos are 0.4 to 0.6 EV brighter than on the 35 mm (hole punch, [477](../X96_477/READMEX96_477.md)). Off: `x96_teledark477_off.txt`.

**So 482 = 479 + the fix of 481.** Every method of classes5 is that of 479, instruction by instruction, except the start line in the log; the two libraries are those of 481.

```sh
python3 build482.py XENIUS_X96_481_UNSIGNED.apk XENIUS_X96_482_UNSIGNED.apk apktool.jar [XENIUS_X96_479_UNSIGNED.apk]     # with 479: checks the line above
```
Reproducible (built twice), only classes5 differs from 481. outsck / dexlayck / refck 0, tyck = the 3 old notes. `../X96_477/verify477.py`: 1040 cases ALL OK. Whole photos on the model of 472, lens switches (1818, 0 wrong) and `../X96_481/test/lib481.py`: ALL OK.
Not checked: a real phone.
