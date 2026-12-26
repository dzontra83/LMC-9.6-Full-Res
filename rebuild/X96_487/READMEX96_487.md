# X96_487 — the 50 MP and the DCG profile share one white balance

Parent **X96_486**. Owner, 26 Dec 07:01: "even though they are setup the same, in values, why is dcg still colder", 07:16: "Yup, so they come out the same". (His two photos were taken with 479.)

## Why they differed
With GCam's own AWB off the photo takes red, blue and the colour matrix from the camera (the gains in the photos are whole multiples of 1/1024: the camera's), and the camera measures the light from scratch in each profile.
JWB comes after that and is a fixed shift: run with the values of his screenshot, the app's own code gives rows 1.0349 / 0.9976 / 0.9680, exactly what is in **both** photos.
LMC's manual Google AWB table is only read when GCam's AWB is on.

| Pair | 50 MP red / blue | DCG red / blue | DCG is |
|---|---|---|---|
| 26 Dec wall, 14 mm | 2.420 / 1.677 | 2.251 / 1.743 | 12 % colder |
| 24 Dec street, 35 mm | 2.416 / 1.456 | 2.320 / 1.496 | 7 % colder |
| 25 Dec living room, 35 mm | 1.829 / 2.073 | 1.845 / 1.980 | 5 % warmer |

So no fixed correction for DCG could do it.

## What is new
`X96Wb487.k` stands in place of `tbt.k` where GCam makes the white balance of a photo (`Lila.T`, `force_wb`; one line in classes.dex). ZSL and HDR+ Enhanced both pass there.
- The first photo keeps the camera's colours, as before. They are kept per lens, in a small file, because a change of profile restarts the app.
- A photo of the **same lens in another profile** takes them over while the light is the same: at most 2 minutes after the last photo with them, 5 after the first; what the camera measures now not further away than 18 %, and once a
  profile has taken part 12 % and 2 stops of what it measured then. Otherwise the camera's own, which are kept from then on.
- It works both ways; the first photo decides. JWB, saturation and the rest stay per profile, on top.
- Photos in one profile only: nothing changes. No lens takes over another lens's colours.
- The RAW highlight clip (382, burnt places white in 12 MP) uses the photo's gains, otherwise burnt lamps would get the difference as a tint.
- Left alone: GCam's own AWB on, "neutral AWB gains" on, white balance not automatic or locked, a camera made of several.

Off: `x96_wb487_off.txt`. Log: `X96_487 white balance lens 4 _p2: camera red 2.251 blue 1.743, uses the one of main from 31 s ago: red 2.420 blue 1.677`.
The viewfinder still shows the camera's own colours.

```sh
sh java/build.sh r8.jar apktool.jar                                                       # java/src/X96Wb487.java -> smali/
python3 build487.py XENIUS_X96_486_UNSIGNED.apk XENIUS_X96_487_UNSIGNED.apk apktool.jar   # patch487.py; Asm28.java: classes.dex keeps dex version 039
sh java/test/run487.sh                                                                    # X96Wb487 on a JVM
```

## Checks
Reproducible (built three times). Only classes.dex and classes5.dex differ from 486. classes.dex: taken apart again, it differs from the parent's in one line, version still 039, class order right, dexlayck 0, refck the same notes as before.
classes5: `acquire.apply`, start line and the new class; outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `run487.sh`, 5984 checks: his pairs in the table and three of 23 Dec, either profile first: the same colours in both; one profile only: every photo as before; every lens its own; too old; other light; phone restarted; file cut
  at every length, 3000 damaged files; off file and everything that is left alone; no folder to write to; burnt places. About 0.2 ms a photo here.
- As before: `../X96_486/verify486.py` (turns, turns485, lamp, quick, few, off, day), whole photos of 472, `verify477.py`, threads, 1818 lens switches: ALL OK.

Not checked: a real phone; GCam's own code with the new class (the phone model does not play `Lila.T`).
