# X96_405 — FAILED, archived (do not install)

First-shot readiness gate on top of exact X96_404. Failed on the device twice; kept here per the
owner's rule that failed builds are archived, not deleted. Full account:
[docs/X96_405_HANDOFF.md](../../docs/X96_405_HANDOFF.md), section 5.

- Parent: unsigned X96_404 APK 67f8f15adcefa854947171c62dc025bc931351573ada70fda81a7397eae00e4e,
  classes5 7b658bbe1b7acc17089defb522524585aea6a97f79bd0a8ed433abd9a1ad71b9.
- Build: `python3 rebuild/X96_405/build405.py XENIUS_X96_404_UNSIGNED.apk out.apk`
  (needs `rebuild/X96_383/af383.py` and `tools/dex/dex.py` on the path as `build404.py` does).
- `reloc306.py` here is the 404 engine re-pointed from insert slot 144 to 145 (assertion, method
  entry copied from `ztemp404`, name `ztemp405`, invoke shift and class_data registration).
- These files are the v2 state (default ON, off marker `x96_gate405_off.txt`).

| Version | APK SHA-256 | Device result |
|---|---|---|
| v1 | f8c6ba09fd18e81e39489eb1d7f643b81c11279109209ab9708bd1e3accd0d94 | crash on open: helper declared `tries_size=0` with a try section → dex rejected |
| v2 | bbeacea106fced8d4c892b3cc6c2d667f051914cbf54c3f0cbf0db36dc80d82d | no pictures: `VerifyError` in `X96V.ztemp405` (v1 clobbered by `cmp-long` in the loop); the whole `X96V` class, including the AF code, was rejected |

**Known bug left in `temp405.py`:** in `gate()`, `a.bin(0x31, 1, 6, 8)` writes the compare result
into v1, which holds the Properties map used again after `goto loop`. Use a free register (e.g. v10)
if this is ever revived. The design itself is not supported by the data (section 4 of the handoff):
the session was already streaming before every crashing burst.
