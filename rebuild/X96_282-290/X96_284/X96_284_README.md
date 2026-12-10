# X96_284 — X300U native linkage hotfix

Base: the exact user-tested XENIUS_X96_283_UNSIGNED.apk from Library. This is NOT the older GitHub X96_281 base. All DEX and other APK entries unchanged; only libtbin.so and libx96cfa187.so modified. No new version marker in log (283 marker still appears). Owner signs.

## Evidence
- `TemporalBinning$N` and `$W` are defined in classes5.dex. N's static initializer calls System.loadLibrary("tbin").
- Both 282 and 283 contain identical libtbin.so, whose BIND_NOW ELF has seven undefined compiler-rt AArch64 outlined-atomic symbols and no DT_NEEDED dependencies. libx96cfa187.so in 283 has two undefined symbols of the same kind.
- The final UW HDR+e shot plans 20 frames, submits initial 12 + 16 paced; 12 results and maps, then eight NO_MATCH timeouts; stand-in throws NoClassDefFoundError: TemporalBinning$N. Source accept150 in X96_281 calls N.p() during registration BEFORE the pacing submission, and its catch handler silently returns. This is a plausible shared mechanism for broken pacing and pre-merge errors. Native loader failure is a strong inference from binary inspection, not device dlopen confirmation.

## Fix
Replace the affected PLT entries in these exact ELF binaries with ABI-compatible ARMv8.1 LSE atomic instructions (CASAL, LDADDAL, SWPAB, SWPAL, SWPA), plus RET. Mark each symbol hidden/defined and remove the obsolete PLT relocation table and dynamic tags. Preserve all other relocations, load segments, JNI exports, code and data. Target-specific to ARMv8.1+LSE hardware; not a generic portable Android build. A clean upstream native rebuild should compile with `-mno-outline-atomics` or link the correct compiler-rt builtins and enforce `-Wl,--no-undefined` (plus target-specific toolchain verification) rather than relying on binary patching.

Build: `python3 build_x96_284.py /path/to/XENIUS_X96_283_UNSIGNED.apk XENIUS_X96_284_UNSIGNED.apk` (clang required). Input native SHA256s enforced. Script validates every atomic relocation and PLT slot, ELF section sizes, unchanged ordinary relocations, all ZIP entries byte-for-byte, stored alignment, CRCs. `readelf -Ws`, `readelf -d`, `readelf -rW` and `llvm-objdump -d --section=.plt` checked outputs: no unresolved named symbols or PLT relocations in either patched library; all 57 ordinary libx96cfa187.so RELATIVE relocations preserved. 2563 APK entries checked. No device execution test available.

APK SHA256: fc17f01e8a23a6c2402e14632eb0c2ebfa10247a54b8f1ce0d953558f049dbc3

## Owner test
1. Cold start main GR3 50 MP ZSL, then repeat twice. Look for normal preparation / registration and JPEG_EXIF.
2. Switch UW, 50 MP HDR+e, 20-frame setting: look for paced capture submissions, all required frames mapped, JPEG_EXIF and no NO_MATCH / 12 MP stand-in.
3. GR1/SR/ER and 12 MP sanity checks, especially low light. No changes to exposure/AF/NR/merge settings or X96_283 stripe correction itself.
4. Capture full x96.txt + logcat if failures persist. The native load repair does NOT separately change DEX pacing or the existing timeout/fallback policy; verify shared root cause first. Future hardening: log full Throwable stack, separate registration failures from pacing and fail closed if frame dimensions mismatch. Do not change Google's requested frame count to conceal a failure.
