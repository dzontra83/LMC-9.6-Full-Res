# X96_385 • Main autofocus probe

Experimental unsigned X300 Ultra build. Based on the GitHub plan at 057411cb. Device test pending.

Main ID3 idle continuous preview uses picture AF (4) and auto-exposed continuous preview requests AUTO antibanding (3). The dark state machine no longer imposes central metering or schedules holds on main. Explicit taps keep the 384 box. The preview sampler clears main candidates. In fire150 the main burst keeps the incoming AF settings, bypassing median, forced distance and picture-to-video overrides. Check AF_RAW for lens motion during bursts. Tele uses the 384 decisions. No stream, session key, exposure plan or merge changes.

AF_REQ includes requested regions and rotation. AF_FRAME adds returned trigger, frame duration in ns and returned AF regions. Null results may be unavailable. Legacy log prefixes remain. Check the long startup marker for X96_385. Empty Download/x96_stockaf385_off.txt plus a force-stop and restart restores 384 decisions while keeping diagnostic logging. Remove it and restart for 385.

Use the same XML and main zoom. In the difficult scene hold a nearby detailed target for 3 seconds, distant for 3, then near for 5. Repeat in landscape and portrait without tapping, then tap foreground. Try daylight and 12 MP and 50 MP stills. Compare actual detail with Download/x96.txt and check for lens movement across the burst. This combined test cannot isolate AF mode from antibanding. Logical ID2 remains a separate experiment.

## Rebuild from extracted root

Python 3.12. Supply the original unsigned APK. No signing key or APK is included in the source archive.

    python3 -I rebuild/X96_385/build385.py XENIUS_X96_384_UNSIGNED.apk XENIUS_X96_385_UNSIGNED.apk
    python3 -I rebuild/X96_385/verify385.py XENIUS_X96_384_UNSIGNED.apk XENIUS_X96_385_UNSIGNED.apk

The verifier checks the distributed unsigned hash, ZIP and alignment, other payloads, four DEX checks and nine simulated camera tests. These tests do not exercise Vivo firmware or Android installation.
    2e4d631ea967de0dc63371fec478966e07a69afeb835e744c25ded260ff9b6b0  XENIUS_X96_384_UNSIGNED.apk
    479526316bca16bbf8858b21609af6eec1befb23a9dc3253804392c2301c42e0  XENIUS_X96_385_UNSIGNED.apk
