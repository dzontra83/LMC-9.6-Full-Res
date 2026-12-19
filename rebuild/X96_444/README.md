# Xenius X96 build 444 — Vivo X300 Ultra

Parent: the exact unsigned X96_443 APK, SHA256 in build444.py.

Two behavioral changes:
- 430 soft lens switching always enabled (both getCameraIdList and onRestart).
- 378 short-shutter motion profile always disabled (all seven flag checks in
  preview, exposure balancing, and capture). The old marker names are retained
  as unused DEX strings/historical banner text, but are no longer consulted.
  The old motion implementation is not physically deleted.

The 443 per-shot night-snapshot queue, existing noise defaults, manual mode,
all native libraries, resources and other APK entries are unchanged.
No device root, firmware or SELinux changes are required.

Rebuild using Python 3.11+:
    python build444.py XENIUS_X96_443_UNSIGNED.apk XENIUS_X96_444_UNSIGNED.apk

Verification: parent hashes, exact opcode matches, branch targets, DEX SHA1 and
Adler32, method tables and all method instruction bodies in the two DEX files,
no remaining active references to either marker, all APK entries/CRCs, and
uncompressed entry alignment (4 bytes, native libs 16384 bytes).
Only classes5.dex and classes7.dex changed. Build log included.

APK is unsigned. Sign with your usual Xenius signing workflow. Device runtime
validation is pending. Delete x96_lens430_on.txt and x96_motion378_off.txt from
Download, since 444 does not consult them. Keep other flags unchanged.
Test: rapid main/tele/ultrawide switching, 2-frame tele HDR+ in low light,
two quick nighttime shots, and a manual exposure.
