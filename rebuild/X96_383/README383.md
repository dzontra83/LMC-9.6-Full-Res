# X96_383 • Rebuild and verify

Experimental autofocus update for vivo X300 Ultra. Read [the test notes](../../archive/docs/X96_383_HANDOFF.md) for the underlying observations, behavior and rollback switches.

## Reproduce

Use CPython 3.12 with its standard library. Run these commands from the extracted source archive root, with your original unsigned 382 APK in that directory. Choose an unused output path. Keep your signed builds and keystore separate.

```sh
python3 -I rebuild/X96_383/build383.py XENIUS_X96_382_UNSIGNED.apk XENIUS_X96_383_UNSIGNED.apk
python3 -I rebuild/X96_383/verify383.py XENIUS_X96_382_UNSIGNED.apk XENIUS_X96_383_UNSIGNED.apk
```

The builder checks the exact parent hash, assembles the new helper in a temporary directory and compares every method after reference relocation. It preserves all other entry payloads, then verifies ZIP CRCs, entry order and alignment. The optional argument `--listing changed.txt` writes the changed methods for local review.

The verifier expects the exact distributed **unsigned** bytes. It reads both APKs, checks the payloads and alignment, and runs tyck, outsck, dexlayck, refck and 19 host tests. The tests interpret selected instructions from the actual DEX with mocked Android APIs. The same verifier can check an already downloaded copy. Signing will change its APK hash. Keep the unsigned APK as the parent for subsequent builds.

| File | SHA-256 |
| --- | --- |
| 382 APK | `4adc21c9a9f386e741ace80757b9c7efa43d53daee108348921d9bf4c0c05cc0` |
| 382 classes5.dex | `e7348c62761aa0c527f21547bc90f67bb050d9ef63f94b2e31e2a2988a32fd11` |
| 383 APK | `fa603f5c6d65d85382ad92fcf5d0ddfab21b2ac7b276ce1cfa6514a6e5b16015` |
| 383 classes5.dex | `6ec26ab19a3dc4d5b9af2a2a33b996b70cad5f2075875cfd985a5a2ff31c7b48` |

For a DEX-only review, extract the original `classes5.dex` as `base.dex` and use the following commands.

```sh
python3 -I rebuild/X96_383/build383.py --dex-only base.dex candidate.dex --listing changed.txt
python3 -I rebuild/X96_383/test383.py candidate.dex base.dex
```

## Source layout

- `af383.py` adds the camera changes. The insertion offsets are specific to the checked parent.
- `build383.py`, `verify383.py` and `test383.py` build, inspect and exercise the result.
- The portable archive includes unchanged copies of `rebuild/X96_382/{dexinfo,reloc306}.py` and the required scripts in `tools/dex/` from [d4805a5](https://github.com/dzontra83/LMC-9.6-Full-Res/tree/d4805a57e44102b88efd9ac9356dc4493c4af6fc). For a working checkout at that commit, only the new X96_383 scripts and notes are needed. No existing scripts need replacement.
- `archive/offline/AF_log_check.html` is an optional local tool for reviewing a lamp test. Open the extracted page in a browser, then select one or more log files. It works without network access. The parser and table update were exercised with synthetic input. Browser layout and real phone logs remain unverified.

The source archive excludes APKs, DEX binaries, native libraries, XMLs, logs, images and signing material.
