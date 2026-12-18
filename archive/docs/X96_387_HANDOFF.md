# X96_387 • ID3 preview key comparison

Unsigned diagnostic based directly on 385. The 386 logical camera routing is absent. Main custom 50 MP capture is disabled in both test arms. No warm-up. Use the known working APK for photographs.

## Test

Sign as usual. Select main 1× and leave the 50 MP profile selected so the high-resolution preview path and key40=1 are exercised. Avoid the 12 MP profile which selects a separate code path. Keep the XML and zoom fixed. No taps or shots. Start with no 387 markers and no x96_stockaf385_off.txt. Force-stop before each run.

1. Hold on the same distant subject in portrait for 30 seconds. Note visible pulsing. Save Download/x96.txt separately.
2. Add an empty Download/x96_keys387_on.txt, force-stop and repeat under the same lighting. Save the second log. Remove the file after testing.
3. Empty Download/x96_probe387_off.txt overrides both arms and restores the parent's high-resolution path after restart. Prefer 385 for normal photography.

## Interpretation

Check for X96_090 open camera 3 with key40=1, X96_387 ID3 omitting or comparison, no added RAW50, onConfigured device=3 and 4080×3064 RAW arrivals. The log indicates which writes Xenius performed. Firmware defaults may still apply. If the omission marker is missing, the experiment is inconclusive. A failed session is a stream result, not an AF measurement.

Both diagnostic arms retain preview and continuous RAW, mode 4 and AUTO anti-banding on normal continuous preview. Both keep uiSwitch_state at 0 and omit scenery.subfunction, even with a legacy keys310 flag. The only intended difference is whether Xenius adds these four vendor entries to main high-resolution session and repeating builders.

| vivo.control key | Default | Comparison |
| --- | --- | --- |
| ai_highresolution | omit | 1 |
| ultra_highresolution | omit | 0 |
| is_ProRaw_on | omit | 2 |
| echo.mode | omit | 2 |

The original 50 MP still key block stays in the APK behind the diagnostic bypass. Prior X96_294 showed that disabling key40 before configuring a main RAW50 reader could prevent preview. X96_325 showed capture failure with Photo values on stills. This preview-only trial cannot establish any key is safe to remove from actual FullRes capture.

## Build and verify

Python 3.12 from the extracted root. Supply the original unsigned parent and a fresh target path.

    python3 -I rebuild/X96_387/build387.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_387_UNSIGNED.apk
    python3 -I rebuild/X96_387/verify387.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_387_UNSIGNED.apk

Only classes5.dex differs. ZIP, DEX and 13 simulated tests are included. Android installation, stream negotiation and AF require the phone.

## SHA-256

    479526316bca16bbf8858b21609af6eec1befb23a9dc3253804392c2301c42e0  XENIUS_X96_385_UNSIGNED.apk
    3a1a8f58d596e7a9dd7393f9a5de6e0c67f3129582babb743c437e747d04c0d4  XENIUS_X96_387_UNSIGNED.apk
    0ae5ec33c89a9bcde58dce9ff1576038b1d1eb5b63d1fad4440478c0f752ae88  out387/classes5.dex
