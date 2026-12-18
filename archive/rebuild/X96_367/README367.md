# X96_367 — tele night: longer shutter, ISO max 800, same noise model as main

Exact parent: **X96_366** (`aa3719fb…25f64ca`, classes5 `c877dfb0…`). Only `classes5.dex` changes (`cap158`, `apply`;
`run` only for the startup marker). Both changes on by default; each has an off file in `Download/`.

## Why (tele vs main, 15 Dec 00:52, same hallway)
| | Tele | Main |
|---|---|---|
| Viewfinder before the shot | 80 ms × ISO 12800 | 60 ms × ISO 4551 |
| Our request | 200 ms, ISO 3200 | 200 ms, ISO 2730 (209 cap) |
| Shot (50 MP frames) | **100 ms, ISO 1705** (cap158) | 200 ms, ISO 1600 |
| Frames vs viewfinder | −2.6 EV | +0.2 EV |
| HDR+e noise model | ×0.5 | ×0.75 (346, main GR1) |
| Same wall in the JPEG | level 40, noise 6.4 % | level 136, noise 1.3 % |

Light per tele pixel at the same shutter is ~3.5× lower (f/2.67 vs f/1.85, smaller pixels): that part stays. ISO above
the tele's analog max (800) is digital gain: brighter, not cleaner, and less highlight headroom.

## 1. Tele HDR+e in low light: shutter kept, ISO max 800 (off: `x96_teleiso367_off.txt`)
`cap158` (X96_158, tele only, run from bracket149's fallbacks) replaced our request with GCam's **first** plan frame
whenever ours had more ET × ISO; at night that is GCam's short bracket (100 ms instead of our 200 ms). Now, before that
fallback: if GCam's plan frame is above **ISO 800** (low light) and our shutter is at least as long as the plan frame's,
our shutter is kept (the 209 policy, max 200 ms in HDR+e) and ISO = min(ours, 800). Example 00:52: 200 ms ISO 800
instead of 100 ms ISO 1705: twice the light, about the same RAW brightness, no digital gain in the RAW.
In brighter light (plan ISO ≤ 800) cap158 is unchanged: GCam's plan frame still protects highlights. Error inside the new
code: the baseline request is kept (cap158's own try).
Log: `X96_367 tele HDR+e low light: shutter kept ET=200000000 ISO=800 (ISO max 800 instead of GCam's plan frame)`.

## 2. Tele GR1 HDR+e noise model ×0.75 like main (off: `x96_telenoise367_off.txt`)
The noise hook's GR1 flag (main 346, UW) now also covers the tele (ID 5) in GR1: HDR+e S and O ×0.75 instead of ×0.5,
so GCam denoises the tele as much as the main. In HDR+ (ZSL) the flag only changes a log line (both 1.0).

## Test
Night, tele, HDR+e, handheld and braced: compare with 366 / with the off files. Expect `X96_367 … shutter kept` and
less grain; the picture brightness should stay about the same. Watch for blur at 1/5 s (89 mm). Daylight tele HDR+e and
ZSL: unchanged. Send `x96.txt`.

## Build and checks
`python3 build367.py XENIUS_X96_366_UNSIGNED.apk XENIUS_X96_367_UNSIGNED.apk`
- Asserts the original instruction at both insertion points; only cap158, apply and the startup marker differ; branches
  on instructions; APK byte equality / alignment.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); disassembly of both blocks read.
- classes5 SHA256 `ec84f2522b13687591a5d8ffbd33e3970930297c0a17ba05fd3afb6a850f1597`
- APK SHA256 `88b9d885034ff857abe91eae17902f770f82f40bfd7d49cd8e26a436d38bf8d0`
- Sign with `apksigner … --alignment-preserved true`.
