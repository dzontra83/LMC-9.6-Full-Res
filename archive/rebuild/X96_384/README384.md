# X96_384 • Rebuild and verify

Experimental autofocus update for the vivo X300 Ultra. The [handoff](../../docs/X96_384_HANDOFF.md) covers changes, on-device checks, log markers and opt-outs.

## Portable build

Use CPython 3.12 with its standard library. Extract this ZIP in a clean directory, place the exact unsigned 383 APK at the root, then run the commands below from that directory. Use a new path for the target. Signing changes the APK hash, so verify before signing.

```sh
python3 -I rebuild/X96_384/build384.py XENIUS_X96_383_UNSIGNED.apk XENIUS_X96_384_UNSIGNED.apk
python3 -I rebuild/X96_384/verify384.py XENIUS_X96_383_UNSIGNED.apk XENIUS_X96_384_UNSIGNED.apk
```

For review, add `--listing changed.txt` to the build command. The builder checks the parent hashes, method tables and unchanged method bodies after relocation. It copies the other entries and checks the archive. The verifier checks the distributed APK hashes, hashes each payload, verifies alignment and CRC, runs the four DEX checkers and executes 31 host tests with Android calls simulated.

For a local replay of the 383 lamp test, use a separate copy of the original log. This optional command compares both APKs with fixed input frames. The exact 16 December trace also enables regression assertions. A later 384 device log should be read directly.

```sh
python3 -I rebuild/X96_384/replay384.py XENIUS_X96_383_UNSIGNED.apk XENIUS_X96_384_UNSIGNED.apk x96.txt
```

To work with the helper DEX alone, extract the parent classes5.dex as base.dex.

```sh
python3 -I rebuild/X96_384/build384.py --dex-only base.dex candidate.dex
python3 -I rebuild/X96_384/test384.py candidate.dex base.dex
```

## Reference hashes

| Unsigned artifact | SHA-256 |
| --- | --- |
| 383 APK | `fa603f5c6d65d85382ad92fcf5d0ddfab21b2ac7b276ce1cfa6514a6e5b16015` |
| 383 classes5.dex | `6ec26ab19a3dc4d5b9af2a2a33b996b70cad5f2075875cfd985a5a2ff31c7b48` |
| 384 APK | `2e4d631ea967de0dc63371fec478966e07a69afeb835e744c25ded260ff9b6b0` |
| 384 classes5.dex | `2d3b8f423870504ee7bdb9b5dbb583a1ce9ee0610cdbcef29b82cc7e88c7aef5` |

## Archive contents

The current patch is in `rebuild/X96_384/`. It reuses the assembler helpers from `rebuild/X96_383/af383.py`, plus `dexinfo.py`, `reloc306.py` and the five DEX utilities from the [repository snapshot](https://github.com/dzontra83/LMC-9.6-Full-Res/tree/d4805a57e44102b88efd9ac9356dc4493c4af6fc). Those dependencies are included. The archive omits APKs, DEX binaries, keys, photos, native libraries, XMLs and device logs.

