# X96_457 — X300 Ultra: tele and 200 mm 50 MP noise model follow the sensor gain (replaces 456)

Parent **X96_455**. Same fix as [X96_456](../X96_456/READMEX96_456.md), now also on the **200 mm** (X96ID 9, the same
S5KHPE tele sensor behind the extender): 50 MP GR1, requested ISO > 800 → k = min(ISO / 800, 4), **S × k, O × k²**.
Off: `x96_telenoise456_off.txt`. Log: `X96_457 tele / 200 mm 50 MP noise model x gain …, ISO N` once per ISO.

**UW dark frame (2026-12-23 07:43, 50 MP, vivo ISO 1600, 17 frames):** GCam's model O 4.4e-5, merged DNG 8.9e-7 →
49× (main 59×, tele before the fix 6.4×). No blotches in the boosted JPEG, only fine grain → **UW unchanged**.
Black: Gr / Gb +0.25 DN, R / B +0.05 DN (JPEG blacks R 5.5 / G 6.4 / B 5.0) — too small to fix.

```sh
python3 build457.py XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_457_UNSIGNED.apk
```
classes5 `66c0e474…f1f7`, APK **`0b3f7f65…a31a`**. Checkers: no new problems (tyck's 3 crg212 notes are 451's).
