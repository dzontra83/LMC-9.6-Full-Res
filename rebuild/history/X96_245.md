# X96_245 — highlight stretch with a shoulder (no clipped lamps)

Base: X96_244 (`../history/X96_244.md`; 243 / 244 untested on the phone).

## Owner lamp test (19:21–19:22, log `fcd8e416`, tele, GR1, ISO ~160, 22 ms)

| shot | path | X96_119 stretch p99.9 → new | clipped px in the lamp face |
|---|---|---|---|
| 19:21:49 | ZSL, Bento ultrashort on (8.7 ms ISO 210 vs 21.6 ms ISO 170 = ~1 EV) | 228 → 245 | 37 399 |
| 19:22:02 | HDR+e (243 daylight noise model applied) | 221 → 245 | 39 154 |
| 19:22:41 | ZSL, `x96_bento189_off.txt` | 241 → not applied | **9** |

The clipping came from our own X96_119 highlight stretch (libtbin `hs_run`): it lifts p99.9 to 245 with slope up to
1.35, so every level above p99.9 went past 255. The Bento frame made no visible difference: GCam plans it only ~1 EV
shorter in this light. (GCam's own result keeps the lamp below white.)

## Change

`code_df` (final YUV, X96_093 / 119) calls `X96Cfa187.x` (own code, `native/cfa187.c` `x245_hs`) instead of libtbin's
`N.x` when the defringe strength is 0 (the build default): the same luma curve up to p99.9 (knee at 128, p99.9 → 245),
then a straight shoulder to 254 at 254 (255 stays 255). Mid-tones and the brightness lift are unchanged; levels above
p99.9 keep their order and detail instead of clipping. Log: `… X96_119 highlight stretch p99.9*1000+new=… X96_245
shoulder=1`.

| marker | effect |
|---|---|
| `x96_hlshoulder245_off.txt` | libtbin's original stretch (clips above p99.9), as 244 |

## Build / tests

- `python3 patch245.py` on the 244 helper (839f8a9d…) → 57d43cde5b65…; tyck / refck 209, 0 problems; `test_237` 56,
  `test_241` 15, `test_243` 8, `test_244` 23, `test_245` 5 (branch structure).
- Native: `native/test_c245.c` (lift to 245, no new clipping, monotonic, ≤ 128 untouched, bright scenes untouched),
  `test_x242gl.py` 13. Lib `d32599de…`, 0 imports.
- `python3 sysz_run.py build_x96_245.py rebuilt_174.apk XENIUS_X96_245_UNSIGNED.apk`
  → SHA-256 1c28bac50ced0b709f01a26de1562ad0deadb8d0419ba6193a8a8ec90422b8d8 (unsigned).
