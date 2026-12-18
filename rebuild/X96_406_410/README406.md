# X96 406 — defaults and Experimental menu cleanup
Exact parent unsigned X96 404 APK SHA256 67f8f15adcefa854947171c62dc025bc931351573ada70fda81a7397eae00e4e.
No 405 code, no vendor or native changes.

- 404 temperature injection permanently enabled with existing native tag, main ID3 restrictions, validation, caching and fail-open handling preserved.
- 390 GCam-first permanently disabled only on main camera ID3; other cameras unchanged.
- Removed the two inverted 346 OFF override controls and the 356 staging control from Experimental. Their gates are permanently equivalent to unchecked; existing stale markers/preferences cannot change them.
- Removed Smart AF neutral button and its callback, leaving only the initialization that sets sm400Enabled=0. Dormant Smart AF methods remain unchanged.
- Preserved the four menu switches and matching callbacks in their original order.
- Eight methods in classes5.dex changed, plus two exact-length log string substitutions. All other entries unchanged. No new methods, register count changes, or relocated try blocks.
- Unsigned APK SHA256 09b13a19e2612291d33f42023d307b1137313458c2c20c3239e666d12b833d66
- classes5.dex SHA256 aa10f9c0241aeb7d372c190bd55d523d463f99e97d3a9d9771cdf9a6a4e6fb46

Reproduce: python3 build406.py XENIUS_X96_404_UNSIGNED.apk XENIUS_X96_406_UNSIGNED.apk
Host verification: exact input hash, fixed byte ranges, DEX checksums, method/field/type/proto/string table consistency, disassembly of unchanged methods, changed branch targets, menu/action matching, APK entry equality, CRC and alignment (2565 entries).
Not runtime tested; no ART verifier available on host. Owner must sign and install. Check Experimental has only four options, no Smart AF, native temp log and GCam-first disabled by design; take one GR1 and one GR3 shot. Do not claim capture crash resolved.
