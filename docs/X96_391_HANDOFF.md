# X96 391 • Main 50 MP HDR+ Bento matching

Base X96 390. No new marker. Leave GPU priority and splitting at their defaults. For this trial remove x96_gfirst390_off.txt if present and force-stop after marker changes. Use ID3 main 50 MP GR3 standard HDR+ with the same 20-frame settings.

## Evidence

The 390 log shows four runs with two GCam planned stills, 20 RAW50 arrivals, then the same retry. The old selector reserved RAW #1 as ultrashort but no GCam timestamp exceeded its timestamp in the new GCam-first route. Original slots 1–19 used regular frames 2–20. Slot 20 had to wait for regular frame 22 in the retry group. The 388 GR3 log placed the tagged ultrashort in slot 19 of 20.

## Change

At fire150 pc 3243, after the inherited Order.take path accepts the burst, arm a counter for ID3 with an ultrashort request. The 358 ZSL budget uses buffered frames plus the two stills. Initialize remaining buffered slots to X96M358 minus two. Only a successful regular removal decrements it inside the synchronized take path. The next slot selects the tagged exposure using the existing queue search, then the final regular frame is consumed. clear150 clears the generation marker and counter. Enhanced, other lenses and declined ordering retain the timestamp logic. Existing missing-frame fallback, retry, shutter wait, pacing, GPU and AF settings are unchanged.

## Test and limits

Look for X96_391 ID3 GCam-first Bento, buffered slots=18 and X96_189 BENTO_ULTRA slot. Expect 20 initial unique RAW50 mappings, one tagged ultra and no X96_272 RETRY on clean shots. Compare FIRST_PICK_MS, LAST_PICK_MS, preview return and the move prompt. Check original JPEG merge counts and highlight quality. Check two quick presses separately. For comparison, x96_gfirst390_off.txt restores the older ordering on restart.

Host replay runs both DEX selectors with timestamp fixtures derived from the four 390 bursts, shifted by a constant per shot. It models initial and retry queues, not Android scheduling or physical exposure. Other tests cover paced arrival, stale state reset, a late or missing exposure, fallback and unchanged retry code. Actual device speed and stability remain unverified. The rule assumes the standard two-still ZSL plan. Revisit if the plan layout changes.

## Reproduce in Python 3.12 from extracted root

    python3 -I rebuild/X96_391/build391.py XENIUS_X96_390_UNSIGNED.apk XENIUS_X96_391_UNSIGNED.apk
    python3 -I rebuild/X96_391/verify391.py XENIUS_X96_390_UNSIGNED.apk XENIUS_X96_391_UNSIGNED.apk

## SHA-256

c86fc6295caa1b338c0bee4b6304c648f7efb718b7f0d74a739efd2b00b2c581  XENIUS_X96_390_UNSIGNED.apk
50f95ce4fc3b236bfb264264f28434dbe03da268796672725769f09005f1bce5  XENIUS_X96_391_UNSIGNED.apk
