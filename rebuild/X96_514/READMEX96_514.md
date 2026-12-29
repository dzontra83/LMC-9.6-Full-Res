# X96_514 — brighter shadows also outdoors at dusk

Parent **X96_513**. Owner, 29 Dec: 16:11, 35 mm photo of 15:57 (GR1, HDR+ Enhanced, a pine in front of an evening sky): "DR not good, I saw the tree better, to dim here"; 16:17, two 85 mm photos of 16:14 (a tree in front of a lit shop, ten minutes after sunset). The sorting faults of the 200 MP mode are not touched here (see the handoff of 513).

## Why the trees were nearly black
- The step of 503 (GCam plans shadows and middle tones 20 of 255 brighter) goes by the amount of light alone and is off from 8e8 ns x ISO on (as the 35 mm sees it). The three photos have 1.5e9, 2.4e10 and 3.3e10.
- GCam itself plans the ground darker at dusk: target 105 of 255 in the pine photo, 128 to 159 in his daylight photos. Nothing brings that back.
- Tree in the finished photos: 14, 16 and 12 of 255; 37 and 39 % of the two 85 mm pictures under 30.

Not changed, both darken too: -0.3 EV (35 mm: in every photo of 29 Dec, also by day; 85 mm: our rule for rooms), and the tone curve in his settings file, which is under GCam's own in the shadows (tree 14 where GCam's gives 17).

## What is new
The same 20 outdoors at dusk, 35, 85 and 200 mm, all 50 MP modes and 200MP. Dusk or a room by day? The amount of light is the same, the colour is not (camera red / blue):

| Light (ns x ISO, as the 35 mm sees it) | outside | rooms by day | in full from | nothing at |
|---|---|---|---|---|
| up to 3e9 | 1.38 to 1.49 | 1.30 and less | 1.36 | 1.30 |
| from 6e9 | 1.32 | 1.25 and less | 1.31 | 1.25 |

Lamps have 0.47 to 0.84. Full up to 4e10, nothing from 8e10 on. No colour known, colour older than 3 s, white balance or shutter by hand: as 513. **14 mm as 513:** at a window it sees the colour of outside (1.42, 1.44).
Off: `x96_dusk514_off.txt` in Download, then start the app again (`x96_shade503_off.txt` takes both away). Log: `X96_514 outdoors at dusk (... ns x ISO, red / blue ...): shadows and middle tones planned 20.0 of 255 brighter`.

How much it gives: 0.6 to 0.95 stops in the dark parts of the pine photo, worked out from the photo; how it looks after GCam's tone mapping only the phone can show.

```sh
sh java/build.sh d8.jar apktool.jar
python3 build514.py XENIUS_X96_513_UNSIGNED.apk XENIUS_X96_514_UNSIGNED.apk apktool.jar
python3 verify514.py SMALI5_513 SMALI5_514 GCAM_SMALI...
```

## Checks here
- `verify514.py`, ALL OK: his three photos get 20; of 146 looked at scenes the 84 under lamps are as 513, 30 of 33 rooms too, 3 get 1.0 to 1.3 of 255; outside the two dim ones get all of it; every lens over all light and colours never darker than 513; off files, old colour, by hand; whole photos frame for frame as 513.
- GCam's own exposure step (emulator, the numbers of the three photos): the ground takes the whole lift, the white keeps its exposure. Our dark frames for lamps still fit.
- classes5 only: `X96Corner502.plan`, `dusk`, `X96Sky505.fresh`, start line. Dex checks as the parent. Built twice, the same file.
