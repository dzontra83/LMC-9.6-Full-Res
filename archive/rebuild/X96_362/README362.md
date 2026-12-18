# X96_362 — tele longer ZSL shutter on by default

Exact parent: X96_361 (`e9b4d3c0…5671`). Only `classes5.dex` changes (`balET254`, `balISO254`, startup marker).

Owner 2026-12-14 13:16: "do it as default". 361's tele rule is now on unless `Download/x96_teleslow362_off.txt` exists
(marker renamed from `x96_teleslow361_on.txt`, branch after `flag154` flipped if-eqz → if-nez in both methods).
Teles (X96ID '5', '9') in ZSL: same ET×ISO, ISO down to 50, shutter cap 20 ms (1/50 s). Main / UW unchanged
(cap 33.3 ms). Example: 1/116 s ISO 214 → ~1/50 s ISO ~92. Log: `X96_283 main/UW ZSL longer shutter …` on tele shots too.

`python3 build362.py XENIUS_X96_361_UNSIGNED.apk XENIUS_X96_362_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems; both flipped sites read.
- classes5 SHA256 `f25434f6f0eac408023186994e4bbcbed1104a0bffca82cee4e85aef4e9f64ec`
- APK SHA256 `ec31ce187496823443c0302a7980aa2cfd6bcb06f20867b0eac3fc8e8349375a`
- Sign with `apksigner … --alignment-preserved true`.
