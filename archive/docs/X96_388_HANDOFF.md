# X96 388 main RAW50 trial

387 saved 8 large JPEGs using enlarged 4080 × 3064 inputs. The log recorded 208 misses across 11 shots. Three GR3 attempts have no corresponding supplied JPEG. GR3 is unchanged in 388.

388 rebuilds the 387 preview edits from the same unsigned 385 parent. Main ID3 keeps continuous picture AF, AUTO anti-banding and tap handling. The high-resolution session and repeating path still skips ai_highresolution, ultra_highresolution, is_ProRaw_on and echo.mode by default. Reader setup and fire150 are restored to 385, including still keys. Existing 387 markers have no effect. For a separate comparison only, Download/x96_keys388_on.txt restores the four writes after restart. x96_probe388_off.txt restores parent session key behavior. Neither marker enables ID3 stand-ins.

On main createHdrPlusFrame next150 miss, the hook closes the input once and returns null to Lila.n, which handles an absent primary image with an empty RawWriteView. Native acceptance is untested. This may lead to missing frames, a stalled shot or a failed save. The guard covers the sb273 fallback in this path only. Other lenses and the separate legacy payload path remain unchanged.

## Test

Sign as usual. Use no 388 markers. Main 1× 50 MP GR1. Hold on a distant detailed scene for 20 seconds, alternate near and far without tapping, take two photos. Save Download/x96.txt and original JPEGs. If preview fails or a shot hangs stop and save the log. Revert to 387 for preview comparison.

Check X96_388 ID3 omitting, onConfigured device=3, reader setup, actual RAW50 arrivals, X96 hdr+ frame substitutions and X96_147 FRAME_MAP timestamps per shot. X96_388 ID3 RAW50 MISS means that input was dropped. Check every burst for missing frames, no stand-ins, and embedded merge counts before calling a result native. Compare focus under matched lighting.

## Python 3.12 from extracted root

    python3 -I rebuild/X96_388/build388.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_388_UNSIGNED.apk
    python3 -I rebuild/X96_388/verify388.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_388_UNSIGNED.apk

## SHA-256

479526316bca16bbf8858b21609af6eec1befb23a9dc3253804392c2301c42e0  XENIUS_X96_385_UNSIGNED.apk
c596085a43b6f09ecc09f371d32b7baa6ded3dbb45c5cec02f45a33bbaad8b74  XENIUS_X96_388_UNSIGNED.apk
