# X96_287 — verifier hotfix
Base: exact working X96_285 APK. Reapplies X96_286 noise tuning with the routing flag in v12, not v11.
Crash: acquire.apply at dex PC 0xEBF: non-reference register v11 (Conflict).
Existing catch handler uses v11 as StringBuilder. Preserve v11 on all noise branches.
v12 is unused by the original noise branch; the new flag does not escape its returning paths, and the exception handler does not read v12.
Compared to 286, exactly 12 instruction words differ (all register substitutions). No other code or native changes. 3360 host routing simulations pass; ZIP CRC/byte comparison all 2563 entries pass.
Host interpreter is not ART. Device installation/startup remains to be verified.
Build: python build287.py XENIUS_X96_285_UNSIGNED.apk XENIUS_X96_287_UNSIGNED.apk
Test: extract classes5.dex from X96_285 as base.dex alongside the scripts; run python test286.py after build (uses patched.dex).
