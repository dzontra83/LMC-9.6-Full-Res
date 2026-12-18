# X96_290 — experimental X300 Ultra lens-switch stability hotfix

Exact base X96_289 unsigned APK: SHA256 `fbc91ab788a8b59029d4f59480900ecfcee5ce121ec1ced21f376868ab1312d7`.

## Diagnosis and scope
The repository handoff `docs/X96_265_HANDOFF.md` lines 267–276 describes two older main-thread SIGSEGVs at ELF-magic reads after lens switches. Their relative PCs are from the older native build, not the current binary. The corresponding X96_289 `x217_install`, `x235_install`, `x239_slot` reads begin at 0x13850, 0x15c08, 0x19df0. The old common `x217_base` at 0x13be0 selected the lowest mapping containing a filename from `/proc/self/maps`, which could be a temporary non-loader file mapping.

## New guard
- `dl_iterate_phdr` selects one unambiguous, actually loaded `libgcastartup.so` by exact basename. A temporary `dlopen(RTLD_NOW|RTLD_NOLOAD)` reference pins that instance only for the duration of the transaction. Re-enumerate and verify the same address, program headers, and name after acquiring the reference. Close it on all exit paths. No permanent pin.
- `/proc/self/maps` is used only to validate read-permission coverage of selected loader ranges, never to discover a library or directly probe arbitrary addresses. Check header and PHDR bounds, ELF header consistency, first LOAD range, non-executable readable LOAD ranges. Read the GNU build-id only from covered PT_NOTE ranges. Cache base, PHDR identity and build-id hash. Invalidate on changed identity, or on loader unload-counter changes if no valid cached hook sentinel can establish the previous installation survives.
- The old hook install, sharpness-table code, ER GPU path and NR GPU path execute under a scoped reference. The single nonblocking guard serializes these paths; a competing entry returns a negative rc instead of using stale state. Existing Java and GPU fallback paths remain in place; their behavior on device still needs testing.
- Defer the expensive first Sabre sharpness-table discovery to `sh219` on a real shot. `classes5.dex` changes exactly one instruction byte: `const/4 v1,1` -> `const/4 v1,3`, for native `t(II)I`. The extra bit grants shot-only discovery; native strips it before the original routine. Unity requires no discovery when no prior boost exists. Open-time updates still use a previously validated cached table. The optional diagnostic marker `x96_gr1_sharpiso219_off.txt` disables the shot call and consequently initial discovery, so leave it off for this build. Default shot tuning unchanged. No new DEX register or branch.
- Original 289 RAW row/column code, noise, shutter policy, all other APK entries unchanged; ELF original 57 RELATIVE relocations unchanged. New 16KiB-aligned RX LOAD, no W+X segment. Added three GLOB_DAT relocations and DT_NEEDED libdl.so for standard Android public functions. Rebuilt SYSV dynamic hash, preserved existing exported names/indices.

## Diagnostics
`-2`: no unique loaded GCam library (normal early before load; retry).
`-290`: another native guarded operation is active (skip).
`-291`: NOLOAD reference could not be acquired (namespace/path incompatibility is possible).
`-292`: selected loader identity changed between lookup and reference (skip/retry).
`-293`: selected mapped range not readable or header invalid (skip).
Existing native success codes are unchanged. Expected healthy `SABRE_QUAD hook rc=1`, `GPU_PRIO hook rc=1`, Sabre split rc=1027; UW GR1 `RAW_COLUMN v285 result=255` and per-shot sharpness 1000/1000. `SABRE_SHARP` open message may be absent if no initial table discovery is needed. Main/tele per-shot factors remain 1100/1050/1000 by ISO.

## Reproduce and test
`python build290.py XENIUS_X96_289_UNSIGNED.apk XENIUS_X96_290_UNSIGNED.apk` (clang, ld.lld, llvm-objcopy, readelf required). ZIP CRC, alignment, exact byte comparison and ELF structural checks are in build script. `test290.py` exercises the actual guard logic with host loader and stubbed original GPU/patch functions:
```
cc -shared -fPIC -Wl,--build-id=sha1 -Wl,-soname,libgcastartup.so fake_gc.c -o libgcastartup.so
cc -shared -fPIC -O2 -DHOST_TEST guard290.c -o guard290_host.so -ldl
python test290.py
```
All six host checks passed, including 80 load/unload cycles plus 160 concurrent lookups. These are Linux host tests, not Android runtime tests or actual GPU/ART tests. The new loader dependency, namespace resolution and actual camera switching must be verified on the Vivo; manual non-loader unmaps are not guaranteed protected by a loader reference. No formal Java-side camera switching state flag was added. The potentially unsafe raw memory scan is removed from library discovery and first sharpness table search is restricted to shots. Switch among main/UW/tele/TC without taking pictures, then capture GR1 ZSL/HDR+e on UW, GR1 main/tele, GR3/ER, and 12 MP. Test during background processing too. Send x96.txt and new crash tombstone if applicable. Keep 289 fallback.
