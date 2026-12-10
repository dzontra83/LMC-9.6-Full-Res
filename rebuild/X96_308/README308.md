# X96_308 — main ZSL EV cap

Exact X96_307 base, SHA256 c37bc0f380e88c6314dc1a3466a8a879e975362081876e85386dbf39e87ca1e2. Only constant operands in `Lacquire;->ev230(J)F` and startup diagnostic string changed. All other methods and APK entries unchanged. No warm-up; all 306 geometry corrections retained. No native, AF, HDR+, noise, telephoto, or exposure-slider modifications. 291 remains independent and optional; combined offsets or manual EV are not subject to this cap.

Curve uses viewfinder exposure time (ns) × ISO, not an indoor/outdoor classifier. Because illuminated indoor and outdoor night scenes overlap, cap the entire main automatic ZSL curve (including lit night) at -0.3 EV. Existing daylight -0.2 EV at T <= 1e9; logarithmic ramp to -0.3 at 2.5e9; flat -0.3 through 1.2e11; logarithmic fade to zero at 3.5e11; zero beyond. No new marker; old `x96_mainev230_off.txt` still disables this curve. Remove that marker for testing. 291 unchecked for isolated testing.

Build: `python build308.py /path/to/XENIUS_X96_307_UNSIGNED.apk /path/to/XENIUS_X96_308_UNSIGNED.apk`. Tests execute the patched DEX method in a limited host interpreter for 10001 TET samples plus band boundaries, compare all method bodies, verify instruction structure and DEX checksums, compare every APK entry, check ZIP integrity and alignment. On-device validation pending. APK unsigned, sign as usual. DEX patch replaces classes5.dex in exact 307 only.

APK SHA256 b1b94f9bb41f6fda3a8c552c03b0cff9f4fa9fac22ea6381f1503d6dc3fc76fc
DEX SHA256 be133aa7b15d8074f563831cd84560db109d17abda9b462692d81737b117638b
