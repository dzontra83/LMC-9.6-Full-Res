# X9U_014 — X9U_013 with the startup crash fixed

**X9U_013 crashed at start** (DB, 23 Dec 12:31): `VerifyError … acquire.apply … [0x1426] cannot access instance field
CaptureResult.STATISTICS_OIS_SAMPLES from object of type Pair`. The new 3x noise block read `Pair.first` / `Pair.second`
with the field ids of the parent dex, but this build adds one field (the VF EIS key reference), which shifts the field
table — so the ids pointed at other fields and ART rejected the whole `acquire` class. tyck does not check field
holder types, so the checkers passed.

014 uses the remapped ids (`p.FREMAP`) and asserts the field names / class. Read-back: pc 5158 / 5171 =
`Pair.first` / `Pair.second`. Everything else is X9U_013 (OPPO keys merged into GCam's session parameters, 3x noise
model S × 8 / O × 40) — see [X9U_013](../X9U_013/READMEX9U_013.md) for the switches and log lines.

```sh
python3 build_x9u014.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_014_UNSIGNED.apk
```
classes2 = X9U_012, classes5 `407a884c…6e6a`, classes8 = X9U_007, APK **`d7a0cd52…d759`**. Checkers: nothing new.
