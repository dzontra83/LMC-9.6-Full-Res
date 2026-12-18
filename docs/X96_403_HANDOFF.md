# X96 403 experimental landscape hold

Rebuild from the extracted patch root with Python 3.11+ and unsigned 396.

```sh
python3 rebuild/X96_403/build403.py XENIUS_X96_396_UNSIGNED.apk XENIUS_X96_403_UNSIGNED.apk
unzip -p XENIUS_X96_403_UNSIGNED.apk classes5.dex > helper403.dex
python3 rebuild/X96_403/test395.py helper403.dex
python3 rebuild/X96_403/test403.py helper403.dex
```

Unsigned SHA256 2d09654be12335068ef6c9dfd0b1a91dd7e3181da034453e8f41e67355b22cd2

Uses 401 A behavior as baseline, rebuilt from 396 with the 400 passive sampler. No spoofing. GPU priority, merge and stream configuration unchanged. Main ID3 FullRes with Full logging. Experimental > Smart AF defaults off. Selection restarts camera. Remove conflicting Download markers x96_far395_on.txt, x96_smart400_off.txt, x96_afhold383_off.txt, x96_stockaf385_off.txt before testing. For emergency disable place x96_smart402_off.txt in Download and force stop. Select Off before removing it.

Uses the 4080x3064 preview RAW grid and recent metadata. Requires landscape, low gyro motion, texture, stable brightness, four samples spanning at least 290 ms, continuous picture passive focus at <=0.1 D and legacy preview safety checks. Sends an AF-off preview at the reported distance using the 383 request path. Two successive detail drops below 70% of the reference release it. Motion, stale data, portrait and tap can end it earlier. Timeout runs on preview callbacks at 2 s with 450 ms cooldown. It cannot restore a stalled camera without callbacks. Acquire pauses new holds for 3 s. No cold shot repair.

X96_400 WOULD_HOLD indicates eligibility. Check X96_403 Smart AF enabled, request hold, restore continuous and actual AF_FRAME mode and distance for acceptance. Compare 20 s fixed bright distant target off/on, then introduce and remove a near hand, pan and tap. Report periodic pulsing, delays and x96.txt. Host checks cover simulated DEX branches with stubbed hardware and injected metadata. Device startup, UI, actual sampling rates and lens response need testing.

## Timing change from 402

Both RAW continuity and the age limit for the last RAW decision are 550 ms, previously 300 and 350 ms. The passive sampler shares the continuity threshold. Existing x96_smart402_mode and emergency marker remain compatible. For a comparison pass an extracted 402 classes5.dex as the second argument to test403.py. With synthetic sharp frames spaced 360.33375 ms apart, 402 stays at run 1 while 403 issues a hold on sample four. The timing comes from the device log. The scene data and hardware responses are simulated.
