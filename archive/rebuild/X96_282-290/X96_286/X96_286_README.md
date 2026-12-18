# X96_286 — UW GR1 noise-model tuning
Base: X96_285 unsigned APK SHA256 567a5238b249649976f607c830fe3957070ee15901d8c7c64691262e7d56cbd8.
Output SHA256 fb797e077d47ecbac71cf933c5fc83231393b2c73289874040e8ac90c9645caf.

Only classes5.dex changes. The acquire.apply noise branch is compacted in place, sharing the identical stock-profile logging tail across existing paths. Existing code item size, register count, try/catch, method and string tables, code outside the noise subroutine, and all native libraries remain unchanged. Existing 50MP and rear-session guards remain. Added target guard: X96ID equals string 4 and quick_save equals 3. Target ZSL low-ISO S/O 0.65/0.60 (existing nzw267 ISO scaling still applies); target HDR+e S/O 0.75/0.75 at all ISOs including daylight. Existing ZSL stock path at requested ISO >= 800 stays unchanged unless existing diagnostic marker bypasses it. Other modes/lenses preserve the original routing, coefficients and log behavior. No horizontal correction, exposure, sharpening, frame count or native changes.

Device log: `GR1 noise 0.65 O x0.6` or `GR1 noise 0.75 O x0.75`. Existing RAW correction logs remain `X96_283 RAW_COLUMN v285 result=15` when all four groups corrected. The noise tuning values are experimental, not physical recalibration. Actual final noise depends on ISO scaling and GCam processing.

Build:
```
python build286.py XENIUS_X96_285_UNSIGNED.apk XENIUS_X96_286_UNSIGNED.apk
unzip -p XENIUS_X96_285_UNSIGNED.apk classes5.dex > base.dex
python test286.py
```
Verification: all 2563 APK entries passed CRC and unmodified entry byte comparison; stored entry alignment preserved (16KiB libs, 4-byte other entries). DEX checksum and SHA1 refreshed. Branch target/instruction boundaries checked; 3360 host-interpreter routing combinations verified against exact baseline with simulated method calls including unchanged ISO scale behavior. This is not a full ART verifier or a device execution test. Sign/install on device, test UW GR1 ZSL/HDR+e and regressions main/tele/ER/GR3. Keep X96_285 as fallback.
