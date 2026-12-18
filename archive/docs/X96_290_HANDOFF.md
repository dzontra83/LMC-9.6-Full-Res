# Hand-off — X96_290 (2026-12-10)

> **Latest update:** [X96_292_HANDOFF.md](X96_292_HANDOFF.md) supersedes the current-build status below. Keep this handoff for 282–290 history and native stability details.

**Latest built APK: X96_290. Provisional device-tested fallback: X96_289. Latest checked-in full source baseline: X96_281.**
X96_290 is a dedicated lens-switch native stability experiment, host-tested but not yet confirmed on the Vivo. Do not describe it as a device-confirmed fix. The owner has the unsigned APK and incremental source patch bundles in the Xenius Builds Library folder; binary APKs remain outside GitHub. The original text-only incremental source files are now archived under [`rebuild/X96_282-290/`](../rebuild/X96_282-290/), with each source blob hash verified against the original bundle.

## Read first / project and rules

LMC 9.6 GCam port for Vivo X300 Ultra (SM8850, Android 17; V2547A / V2562 variants in testing), package `org.codeaurora.snapcam` in the current tests. Real 50 MP through GCam HDR+, not upscaled 12 MP. Rear IDs: main 3, UW 4, tele 5, TC 9 (some session routing aliases 9 to 5). ER = quad RAW remosaic to Bayer before GCam; SR = vivo-remosaiced Bayer; GR3 = quad RAW10 / merge 3; GR1 = quad RAW16 / Sabre merge 1 with quad-corrected shaders. 12 MP path remains separate.

- Work in English. Build unsigned APKs named `XENIUS_X96_NNN_UNSIGNED.apk`; owner signs with usual key.
- Keep GCam's native exposure, alignment, merge and image rendering behavior where possible. Do not silently swap real 50 MP data for enlarged 12 MP or claim an unverified fallback is true 50 MP. Do not reduce requested frame count to hide a failure. Keep up to 30 where safe; preserve tele exposure unless asked.
- Do not commit APKs, signing keys, device logs, photos, RAW dumps, DEX, native binaries, proprietary GCam/Vivo libraries or extracted GLSL. Respect original project credits/licenses. Use original source patches and tests only.
- Previous full handoff: [X96_265_HANDOFF.md](X96_265_HANDOFF.md), includes updates through 281 and original crash diagnosis. [X200U_HANDOFF.md](X200U_HANDOFF.md) is separate; do not apply X300U assumptions to X200U. X200U probe v11 required a RAW16-only photo session; close VF before the burst and restore it afterward. X300U currently uses the existing warm-up path, not an assumed X200U session redesign.

## Build provenance and reproducibility

| Artifact | SHA-256 (unsigned) |
|---|---|
| X96_283 | `46022d872d064f79e786784712b73d2b6430896e6f2ee7a8e342869e14215408` |
| X96_284 | `fc17f01e8a23a6c2402e14632eb0c2ebfa10247a54b8f1ce0d953558f049dbc3` |
| X96_285 | `567a5238b249649976f607c830fe3957070ee15901d8c7c64691262e7d56cbd8` |
| X96_286 (rejected) | `fb797e077d47ecbac71cf933c5fc83231393b2c73289874040e8ac90c9645caf` |
| X96_288 | `321cfb895120f588057b46fa72d393efebb99ea75f076f935bcc5a28b8d4ff22` |
| X96_289 | `fbc91ab788a8b59029d4f59480900ecfcee5ce121ec1ced21f376868ab1312d7` |
| X96_290 | `3d888ae996094ff01b1e7764e6657fcce394aa4cdd89a677c6ac45105ed3b560` |

The 282+ chain was originally built outside this repository; the recovered incremental source files are now checked in under [`rebuild/X96_282-290/`](../rebuild/X96_282-290/). The owner's 282 cold-start hotfix is NOT the reverted Claude 282. Exact parent 282 SHA256: `c33f8d1e5d90f184267d326a48ec5c32dfccef607f6508f809eb9ffd93aa0331`. Do not build from 281 and call it 290. Recover the actual 289 APK and `XENIUS_X96_290_SOURCE_PATCH.zip` from the owner/Library. That ZIP includes guard290.c, tramp290.S, guard290.ld, build290.py, build_x96_284.py, fake_gc.c, test290.py and build notes. Exact-parent rebuild:

```sh
python3 build290.py XENIUS_X96_289_UNSIGNED.apk XENIUS_X96_290_UNSIGNED.apk
```

Requires clang, ld.lld, llvm-objcopy and readelf. Build verifies exact parent hash, ZIP CRC, alignment, entry comparisons and ELF layout. If reconstructing earlier stages, use matching `XENIUS_X96_NNN_SOURCE_PATCH.zip` packages: 283 includes patch282.py / patch283.py; 284 build_x96_284.py; 285 build285.py; 287 build287.py (takes 285, NOT 286); 288 build288.py; 289 build289.py; 290 build290.py. 286 is an intermediate failed build; do not use it as a base. The checked-in [X96_281 source](../rebuild/X96_281/) is historical full source, not a complete 290 rebuild.

## Changes since 281

| Build | Change / evidence |
|---|---|
| 282 | Silent discarded 50 MP warm-up with 30 s restart cooldown; preserve existing retry/fallback safety nets. The 289 logs show warm-up and cooldown. Cold-start on all devices remains a regression test, separate from lens switching. |
| 283 | GR1 Sabre 1.10 below ISO 800, 1.05 at 800–1599, unity above; UW added to existing main ZSL exposure trade (up to 33.333 ms, ISO floor 50, preserve ET×ISO, do not shorten existing longer exposure, manual shutter respected). Global even/odd column gain matching for ER/GR1, not SR/GR3/12 MP. |
| 284 | Native linkage hotfix: seven unresolved outlined atomic symbols in libtbin and two in libx96cfa187 replaced with ARMv8.1 LSE stubs. Device working after 283 NoClassDefFoundError / failed frame registration; loader failure inferred from ELF. Clean future source builds should use compiler-rt or -mno-outline-atomics, verify no undefined symbols. |
| 285 | Spatial RAW column correction before Sabre, UW ID4 GR1 8192×6144 only; preserved other paths. 128×128 tiles and confidence-weighted interpolated calibration estimates, four CFA groups, same-color antisymmetric integer transfer. Held-out RAW RMS reduction 76%. Device vertical stripes substantially reduced. |
| 286 | UW GR1 noise tune: ZSL S/O 0.65/0.60 (existing frame/VF ISO scaling retained; ISO >=800 stock); HDR+e S/O 0.75/0.75. Startup VerifyError in acquire.apply because v11 was clobbered in exception path. Rejected. |
| 287 | Reapply 286 on 285 using v12 instead of v11 (catch uses StringBuilder); 3,360 host routing combinations passed; device startup works. Noise improvement not meaningful in early JPEG comparison. |
| 288 | UW GR1 per-shot Sabre sharpness unity (1000/1000), other lenses retain ISO-dependent factors. Lower noise, residual row pattern. First open may still see 1100 before active session ID is set; actual shot re-evaluates ID. |
| 289 | Combined spatial row + column RAW correction, UW GR1 only. Native-only patch on 288. Owner confirmed improvement; all 37 RAW corrections 255, real 50.3 MP JPEGs saved, no frame timeout in the two UW GR1 tests. Provisional stable fallback. |
| 290 | Scoped loader reference, safe loader-based discovery, range checks, cached native installation/identity and concurrency guard. Host validated, awaiting device results. |

## X96_289 image-quality baseline (preserve in subsequent stability changes)

UW ID4 GR1 only, 8192×6144, RAW16, Quad Bayer. Both passes use 128×128 tiles, confidence gating and smoothly interpolated local gain estimates (not interpolated image pixels); antisymmetric integer transfers preserve same-color 2×2 sums and original black/clipped samples. Existing negative-stride internal dispatch selects GR1 before native processing; other modes route to original 283 correction where applicable. 64 black / 1023 white. Adaptive, not factory calibration; scene dependence remains possible.

Original single RAW held-out row RMS 1.818 → 0.484 (73.4%, 9,151 samples); descriptive combined full-frame column 2.137 → 0.343, row 1.805 → 0.326. Device 289 JPEG comparison, four smooth ceiling regions: HDR+e horizontal pattern 0.984 → 0.112 (~89%); ZSL 1.359 → 0.135 (~90%). Framing/brightness differed slightly; not a controlled equal-exposure comparison. Vertical pattern remains small. Actual HDR+e ISO229 / ~1/56s, 20 frames; ZSL ISO133 / 1/30s, 17 frames. Median prep ~418/412 ms; shot-to-save ~18–19 s. Need performance and other-scene regression checks.

Keep UW GR1 sharpness 1.00 and 287 noise coefficients for now. Other lenses 1.10/1.05/1.00 by ISO (main/tele), other modes unchanged. Leave the default custom Sabre merge and stock guide (hook mode 17). Existing `x96_stripe283_off.txt` bypasses both corrections. Remove diagnostic `x96_gr1merge240_off.txt`, `x96_gr1halfcell236_off.txt`, `x96_gr1fit240_off.txt` for normal tests. RAW dump (214) only when requested. Log `X96_283 RAW_COLUMN v285 result=255`: low nibble column, high nibble row, four CFA groups each. 15 = column only, 240 = row only, 0 = none; mask is an estimator activity indication, not proof of corrected JPEG. Logs keep old version labels; do not infer APK version from them.

## X96_290 lens-switch stability hotfix

Two earlier crashes on Dec 9 14:54:53 and 15:13:56: main thread SIGSEGV SEGV_MAPERR in libx96cfa187.so, old build ID 3918f3ecef9e8919, relative PCs 0x151dc/0x193c8, `ldrb w8,[x0]; cmp w8,#0x7f` after helper returned a non-null pointer. Both ~50–150 ms after lens switch/reopen and repeated merge/RamPatcher calls. Mapping race suspected; distinct from first-shot HAL error 4. In actual 289 the corresponding reads begin at 0x13850 (x217_install), 0x15c08 (x235_install), 0x19df0 (x239_slot), old x217_base 0x13be0. Do not reuse old offsets for new binaries.

290 changes only libx96cfa187.so and one instruction byte in classes5.dex (sh219: const/4 v1,1 → v1,3; bit signals real shot to native t(II)I, stripped before original call). RAW row/column code is byte-identical to 289; no noise, shutter, AF, frame policy or shader changes. Native implementation:
- Enumerate loader modules with dl_iterate_phdr; exact basename libgcastartup.so, require unique candidate. Acquire scoped dlopen(RTLD_NOW|RTLD_NOLOAD), re-enumerate and verify base, PHDR identity and name; release on all exit paths. No permanent pin. This protects against normal loader unload, not arbitrary manual munmap.
- /proc/self/maps only for validating readable coverage of selected loader ranges, no longer for discovery. Check ELF/PHDR bounds and readable LOADs, build-id from covered NOTE. Cache base + PHDR identity + build-id hash; invalidate on change / unload-counter changes unless valid sentinel establishes prior hook survives.
- One nonblocking guard serializes old hook installs, sharpness table code, ER GPU and NR GPU operations. Conflicting calls skip with negative rc; actual device fallback behavior is unverified.
- Defer first Sabre table search to real GR1 shot (sh219). Unity requires no table discovery absent prior boost; open may update previously cached validated table. No explicit Java-side switching flag added; do not claim scanning is completely forbidden during lens transitions. Leave `x96_gr1_sharpiso219_off.txt` absent (it disables the shot call).
- New 16 KiB-aligned RX LOAD, no W+X segment, original 57 RELATIVE relocations retained, 3 GLOB_DAT relocations and DT_NEEDED libdl.so, SYSV hash rebuilt; original exported indices/names preserved.

Native diagnostic rc:
| rc | Meaning |
|---|---|
| -2 | No unique loaded target yet; retry |
| -290 | Guard occupied; skip |
| -291 | NOLOAD reference failed (namespace/path compatibility possible) |
| -292 | Loader identity changed; skip/retry |
| -293 | Selected range unreadable or invalid header; skip |

Expected success: SABRE_QUAD hook rc=1, GPU_PRIO hook rc=1, split rc=1027, UW GR1 correction 255, per-shot sharpness 1000/1000. Initial SABRE_SHARP log can be absent. Verify actual JPEG, not only these logs.

Host tests (not Android, GPU or ART validation): 80 load/unload cycles, 160 concurrent lookups, unreadable mappings rejected, temporary non-loader mapping exclusion and cache invalidation passed. ZIP integrity 2,563 entries. Reproduce guard test with source bundle:
```sh
cc -shared -fPIC -Wl,--build-id=sha1 -Wl,-soname,libgcastartup.so fake_gc.c -o libgcastartup.so
cc -shared -fPIC -O2 -DHOST_TEST guard290.c -o guard290_host.so -ldl
python3 test290.py
```

## Review follow-up (2026-12-10)

See [X96_290_REVIEW.md](X96_290_REVIEW.md): original source archive committed and hash-verified, caller-level ER/NR fallback audit, additional host contention tests and log checker. Full normal source migration remains gated on 290 device verification. ER has an existing CPU remosaic fallback; NR CPU fallback is not equivalent to GPU-only luma/WB. Other-sensor stripe correction must be measured before widening the scope. No new APK in this review.

## Next session / acceptance tests

1. Ask for X96_290's fresh x96.txt and any crash tombstone / Prop or logcat. Older log entries are historical: compare timestamps and APK/build identity. Do not assume 290 fixed crashes until verified.
2. Stress switch main ↔ UW ↔ tele ↔ TC repeatedly (no shots, then with ongoing processing); check native exit reasons and guard rc. Verify no library resolution regressions, no stuck patching or changed noise/sharpness.
3. Capture real 50 MP UW GR1 ZSL + HDR+e, then main/tele GR1, ER/GR3, and 12 MP. Check frame maps, timeouts, stand-ins, JPEG resolution, AF, black level, metadata, raw correction masks and elapsed time. Check daylight/foliage/low light; don't adjust imaging while debugging stability.
4. If 290 fails, roll back to exact 289; isolate loader namespace, rc or GPU fallback before adding more patches. If first-shot soft or fails, inspect HAL error 4 and stand-in separately; never treat upscaled stand-in as successful native 50 MP.
5. Optimize preparation latency only after correctness and stability are confirmed. Keep X200U work isolated.
