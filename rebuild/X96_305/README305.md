# X96_305 — Experimental menu gate switch

Based on exact X96_292 with the X96_304 one-shot gate diagnostic retained. The only APK entry changed is classes5.dex. No changes to native libraries, AF request algorithm, sensor modes, exposure or HDR+.

## Usage
Experimental menu -> **RAW50 preview gate switch (305, first shot)** -> Done (existing camera restart). Default OFF. ON uses the same main ID3 50MP warm-up -> verified discarded RAW50 image -> key40=0 preview -> key40=1 before first real RAW50 burst path validated in 304. Gate remains on through retries and subsequent captures in the session. Force-stop/reopen after at least 35 seconds from the previous warm-up for another test. No Download marker required; old x96_304_gate_switch.txt is ignored. The other four Experimental switches still support their existing marker/pref behavior. Internal preference x96x_x96_gate305_ui uses existing setKeyStringSync/MenuValue and cache invalidation. Only a value of 1 enables it; absent/other values are off.

Test with same scene and light conditions in landscape, 50MP GR; record 20-30 seconds before one capture. Compare OFF and ON in separate sessions. Clear or save x96.txt before each run. Look for X96_305 preview key40 off readback=0 and X96_305 shutter key40 on readback=1. If no warm-up due to cooldown, the test does not arm. If gate re-enable fails, burst submission is aborted by existing diagnostic. This is not a proven autofocus fix. Android runtime and checkbox behavior not tested on-device.

## Build and validation
`python build305.py /path/to/XENIUS_X96_292_UNSIGNED.apk /path/to/XENIUS_X96_305_UNSIGNED.apk`
`python test305.py`
Exact parent hash verified. All 2563 APK entries compared, CRC valid, all stored data aligned (native 16KiB). 12 expected modified methods compared to 292; DEX checksums, branch targets, try ranges, invoke register bounds pass. Menu bytecode manually inspected: both arrays expanded to 5 entries, checkbox index 4 maps to same internal key for reading and writing, the preference-only key bypasses file detection. Static validation is not ART/device verification.

Small patch: replace classes5.dex in original 292 or 304 APK with the provided DEX, then sign with same certificate. Full APK unsigned; sign as usual. No old marker needed.
