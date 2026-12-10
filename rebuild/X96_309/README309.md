# X96_309 experimental AE stability guard

Exact X96_308 parent; SHA256 b1b94f9bb41f6fda3a8c552c03b0cff9f4fa9fac22ea6381f1503d6dc3fc76fc.

The reported GR3 bad shot at 21:37:20 used searching AE and a 2.15x larger regular RAW exposure product than the next shot at 21:37:48. Scene equality is not independently established; this is a targeted metering experiment, not a demonstrated fix.

Hook `ShutterButton.performClick()` in classes3 before the original superclass/listener path. Reflectively call the existing acquire BiFunction with an independent command. Guard main camera automatic 50MP ZSL only. Use existing preview `Lpro` exposure and AE state, publish session-bound snapshots. Require two successive converged or locked samples with ET*ISO within 85–115%, fresh within 550 ms. Asynchronously post a Runnable every 100 ms, with 2500 ms deadline. Coalesce pending taps; cancel on camera/session changes, detached/hidden/disabled shutter or incompatible mode. Timeout releases best-effort shot, so it may still be incorrectly exposed. No sleep on camera callback; no RAW50 warmup, no change to exposure or HDR+ engine. Retired warm282 and warmstamp282 slots are repurposed for metering sample/readiness only; old warmInner282 is not invoked. Original click path is retained on initial reflection failure. Other shutter paths that bypass performClick (e.g. hardware keys) are not verified.

Log: `X96_309 AE guard deferred shutter`, `released stable`, `released timeout`, `cancelled`, `reflection failure`. Stable clicks pass immediately and do not spam logs. Startup diagnostic identifies 309.

Build: `python build309.py /path/to/XENIUS_X96_308_UNSIGNED.apk /path/to/XENIUS_X96_309_UNSIGNED.apk`. Python 3.12+. Only classes3.dex and classes5.dex change; all other APK entries match. Checked APK CRC/alignment, class data relocation (all other classes3 code items byte-equal), helper method IDs, branch targets, invoke registers. Replay model `python replay309.py x96.txt` reproduces bad-shot defer / good-shot pass. Android ART verification, actual GUI click path, and capture quality are pending on-device validation.
