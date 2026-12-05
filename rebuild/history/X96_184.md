# X96_184 rebuild

Current device-tested diagnostic baseline. Read [the detailed handoff](../../docs/X96_184_HANDOFF.md) first, including 184 test results and open issues. [Exact source ZIP](../../source-archives/XENIUS_X96_184_SOURCE.zip) includes generated helper DEX as well as sources. The extracted source files here match that archive byte-for-byte; historical build notes are preserved.

Requires exact owner-supplied 183 APK, SHA-256 `50cea2eca1e23af177ee89c3a3a548b834a8a65a292bbd90733d9068f8db4b17`. Do not use the 173 or original LMC APK directly. Python 3.11+.

```sh
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_184.dex
python3 tyck.py classes5_184.dex
python3 patch_native184.py /path/to/183.apk
python3 build_x96_184.py /path/to/183.apk /path/to/184.apk
sha256sum /path/to/184.apk
```

Expected output SHA-256: `7353daada63b428f2db8324fbae35b4f1b2d065b1a75514b7378f4f3c89053d0`. Output unsigned; owner signs locally. The checked-in helper_gen.py already incorporates patch184.py, so do not apply it twice. Only classes.dex, classes2.dex and classes5.dex differ from 183. Do not commit APKs, signing keys, private logs or photos.
