# Xenius 390 • Main 50 MP HDR+ timing trial

Parent is unsigned 388. No changes to GPU priority, GPU splitting, AF, preview vendor settings, frame counts, exposure or native libraries. The existing 388 controls remain valid. Remove x96_gpulow235_off.txt and x96_gpusplit239_off.txt if present. Force-stop after marker changes.

## Test

1. Main ID3, 50 MP, GR1, standard HDR+ (ZSL), same XML. Start without test markers. Collect three photos, including a closely spaced second press. Check viewfinder responsiveness, clicks, progress and saves.
2. Save Download/x96.txt and original JPEGs. Compare timestamps and unique physical frame mappings against embedded merge counts. Watch for RAW50 MISS, losses, driver resets and AF movement.
3. For a matched comparison place x96_gfirst390_off.txt in Download, force-stop and repeat. This leaves probe and timing settings identical. Remove it and restart for the normal 390 trial. Keep the old x96_gfirst358_on.txt absent, particularly when testing other lenses.
4. Check Enhanced separately. Its launch ordering uses the existing 366 path. The 388 first HDR+ Enhanced attempt experienced camera driver death. This build does not address that failure.

## Mechanics

The only changed method bodies apart from the startup label are in classes5.dex.

- flag154 defaults the existing 358 GCam-first switch on for ID3. The unchanged classes6 Order.take excludes Enhanced. For eligible ZSL bursts it posts the initial group with the existing 60 ms delay so GCam's two own stills can go first. This bypasses the lone leading RAW on that route. The six-request initial limit and subsequent pacing stay as in 388. The original lone-first fallback remains when Order.take declines the burst or the rollback file is present. A successful post does not guarantee driver acceptance. Look for the X96_358 burst sent line and compare sensor timestamps. The X96_390 ID3 flag message alone only shows eligibility.
- probe213 skips costly diagnostic RAW reads on all lenses unless Download/x96_rawprobe390_on.txt exists, in which case 388 logging rules apply. Other logging remains unchanged.
- next150 logs X96_390 FIRST_PICK_MS and LAST_PICK_MS from monotonic X96BT223 to the first and expected last frame picked from the queue, before preparation. These follow the existing 365 counter, so leave x96_donetoast365_off.txt absent. They do not measure the touch timestamp, merge completion or disk write. Check JPEG shot logs for merge time. No speedup is established until phone testing.

## Rebuild and verify

Python 3.12 from extracted root with the original unsigned 388 APK. Use a new destination.

    python3 -I rebuild/X96_390/build390.py XENIUS_X96_388_UNSIGNED.apk XENIUS_X96_390_UNSIGNED.apk
    python3 -I rebuild/X96_390/verify390.py XENIUS_X96_388_UNSIGNED.apk XENIUS_X96_390_UNSIGNED.apk

## SHA-256

c596085a43b6f09ecc09f371d32b7baa6ded3dbb45c5cec02f45a33bbaad8b74  XENIUS_X96_388_UNSIGNED.apk
c86fc6295caa1b338c0bee4b6304c648f7efb718b7f0d74a739efd2b00b2c581  XENIUS_X96_390_UNSIGNED.apk
