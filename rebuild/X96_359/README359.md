# X96_359 — 358 capture work + 357 noise defaults

Chain from your exact X96_356 (`30098d98…f868`):
1. `rebuild/X96_358`: `python3 build358.py XENIUS_X96_356_UNSIGNED.apk XENIUS_X96_358_UNSIGNED.apk`
   (needs `classes6.dex` from `java/build.sh`; here taken from the owner's 358 APK and checked: `ad2a4fa5…e9a1`, as README358;
   run with `PYTHONPATH=tools/dex`). Reproduced byte-for-byte: classes2 `0e98968d…`, classes5 `fc2799c5…`, classes6 `ad2a4fa5…`,
   APK `eb16ba7c64cd072b620292de6d8e81d771eca08157148ca477a0dff66f928b1a`.
2. `python3 build359.py XENIUS_X96_358_UNSIGNED.apk XENIUS_X96_359_UNSIGNED.apk`: 357's change on 358 (sites found by
   pattern, not fixed pcs): `x96_noiseiso267_off.txt` / `x96_hdrenoise243_off.txt` become `*_on.txt` and the branch after
   `flag154` flips, so both noise cuts are off by default (`*_on.txt` brings them back). Only `classes5.dex` differs from 358.

Defaults are 358's (burst in one piece, shutter wait, stand-in colours, ring, viewfinder recovery on; viewfinder pause
`x96_novf358_on.txt` and stills-first `x96_gfirst358_on.txt` opt-in) plus 357's noise defaults.
See `docs/X96_358_HANDOFF.md` for the capture work. The other session's signed "357" (358 precursor + "tele crops 170 / 340")
is not in this chain; its tele-crop change has no source in the repo.

- tyck / outsck / dexlayck / refck: 0 problems (247 methods); disassembly of both sites read.
- classes5 SHA256 `fb6a68f21526a8480310892af10265d4ec4e90aefd10bae6cd41fc986691535b`
- APK SHA256 `e75f34e7d93bf0242ab392f6746c6c63ef0cfcbc11378d0b40b8cc6e57e717a3`
- Sign with `apksigner … --alignment-preserved true` (README358).

## Device result (owner, 14 Dec 2026 10:3x)
X96_359 running (startup marker), 5 × 50 MP shots, 5 JPEGs, 5 `X96_358 burst` lines, 0 CAPTURE_FAILED, 0 BUFFER_LOST,
no stand-in, no 267 scaling line (noise cut off as intended). Owner: "Everything looks fine."
