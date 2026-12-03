# X96_184 — measured motion and native metadata audit

Baseline: exact X96_183_REVERSE_NATIVE_AUDIT_UNSIGNED.apk (SHA256 50cea2eca1e23af177ee89c3a3a548b834a8a65a292bbd90733d9068f8db4b17). Output: XENIUS_X96_184_MEASURED_MOTION_NATIVE_AUDIT_UNSIGNED.apk. SHA256 7353daada63b428f2db8324fbae35b4f1b2d065b1a75514b7378f4f3c89053d0. Unsigned; not device tested.

## Trace and changes

1. Gyroscope: `Lila.L` queries the provider using physical sensor timestamp, exposure time and rolling-shutter duration with padding. `Lppj/Lpph/Lppi` implement Google's Java SensorManager ring; `Lppi` uses actual gyroscope event timestamps and XYZ. 184 adds an independent opt-in client on main 50MP camera open/resume, closes it on stop/switch, checks Camera2 timestamp source REALTIME, and copies the actual samples inside the synchronous callback (before pooled samples are returned). `Ltbt.w` now sends FrameMetadata and its source result to the existing acquire hook. For matched main ZSL only, read timestamp, ET and rolling skew directly from the physical TotalCaptureResult. Query from timestamp -5ms through timestamp+ET+skew+5ms. Attach measured vector only when timestamps strictly increase, values are finite, at least two samples exist and sample coverage includes the entire physical exposure/readout interval. Otherwise leave original vector untouched. The check cannot guarantee the native engine will accept the vector or that the HAL clock claim is truthful; verify logcat. Marker: x96_motion184.txt.
2. Sharpness: `Limw.onRescore` uses `Liik.b/Llsp.b(timestamp)` for Java score cache. Missing cache entries formerly became -10, except all-missing fallback to native input. 184 preserves the native input score for each missing cache entry, including mixed-cache cases. This change applies to all modes, not just FullRes. The native score may itself be unknown; do not claim registration fixed. Missing-cache logging in this method is removed by the fixed-size patch; native PrepShot diagnostics remain. Native sharpness measurement registration was not located as a verified callable setter. Do not copy old scores, fabricate a score, or add synthetic viewfinder frames. Test native PrepShot warnings again.
3. Noise model: `Ltbt.w` originally invokes port `NoiseMODELer.BuildNoisePairs` before X96 multipliers. 182 only removed the latter. 184 can bypass both stages for matched main ZSL if the four-pair input equals the actual physical result's SENSOR_NOISE_PROFILE. If absent/different/incomplete, preserve legacy path. Marker x96_physical_noise184.txt. This is a per-frame HAL noise-profile test, not proof that the native static noise model's minimum ISO is corrected.
4. TetModel: native validation reports first gain 0.3, minimum >=1; separate native noise warning expected ISO 50 vs 22.026432. `Ltbt.u` selects float vendor ISO range if present, otherwise standard Camera2 sensitivity range; `Ltbt.x` passes it into `StaticMetadata_iso_range_set`. 184 logs the exact selection and standard HAL range, max analog ISO, timestamp source, exposure range. Actual source of invalid TetModel waypoint not established, so no constant or validator patch. The native noise-model minimum may be independent of per-frame noise coefficients.
5. Viewfinder TET: `Ltbt.z` uses vendor Live HDR parameters and AE results. 183 logs show vendor fields absent. The native short TET is zero, not a confirmed measured value. Preserve absence; do not substitute requested short PSL exposure, reference exposure, or arbitrary constant. Existing 183 audit retained. Root cause of zero short TET remains unresolved.
6. 12MP control: opt-in bypass of X96_123 final RGB legacy defringe/stretch hook (`x96_clean12_184.txt`). Other port settings remain in effect; not equivalent to stock Pixel firmware. 50MP RGB path unchanged.

All marker experiments independently opt-in. Default 183 exposure, replay scheduling, capture retry, black lock, legacy noise behavior and reverse marker retained. No exposure or tone-curve manipulation, no native .so modifications. Only classes.dex (Limw.onRescore), classes2.dex (Ltbt.w), classes5.dex (three existing helper methods modified, seven new methods) differ. 193 helper methods pass local static type-flow and invoke-word checks. External method names checked against baseline; 2562 archive entries checked. No Android ART/device testing.

## Test sequence

Keep same XML, GR, Bento ON, x96_replay177.txt; remove x96_reverse183.txt, x96_raw_probe181.txt and x96_noise_zsl182.txt. Remove all three new markers for baseline. Clear logcat if desired (`logcat -c`) before test. Force stop/reopen after changing markers (cached per process). Use static lamp scene, TV off, same framing.

- A: 50MP ZSL, no new markers.
- B: add x96_motion184.txt, force stop/reopen; 50MP ZSL, then 50MP HDR+e control. Look for `X96_184 MOTION attached measured samples` and whether native gyro warnings disappear. If clock not realtime or insufficient coverage, original vector retained.
- C: keep motion marker, add x96_physical_noise184.txt, force stop/reopen; 50MP ZSL. Look for `PHYSICAL_NOISE bypassed NoiseMODELer and X96 scaling`.
- D: remove both motion/noise markers, add x96_clean12_184.txt; 12MP ZSL and HDR+e. Look for `12MP RGB legacy hook bypass`.
- Collect original JPEGs in capture order, x96.txt and full logcat (`logcat -d -v threadtime > /sdcard/Download/x184_logcat.txt`). No PGM needed.

## Rebuild

Source includes patched helper generator, delta script from 183 (`patch184.py`, `motion184.inc`), original-Dex patch script and APK repackage script. Use exact 183 APK.

```
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python helper_gen.py classes5_184.dex
python tyck.py classes5_184.dex
python patch_native184.py /path/to/183.apk
python build_x96_184.py /path/to/183.apk /path/to/184.apk
```

Do not run patch184.py on already-patched helper; use it with 183 helper only. No signing certificate available; output is unsigned as 183.
