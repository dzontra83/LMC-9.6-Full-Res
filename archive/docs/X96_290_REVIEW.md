# X96_290 review follow-up — 2026-12-10

Status: 290 remains the latest experimental APK, 289 remains the device-tested provisional fallback. The review does not change the APK. The current conversation contains no device results from 290; the supplied latest x96.txt predates 290 and only covers UW GR1, so neither ER nor GPU NR acceptance is established.

## 1. Source preservation — complete

The original text source from the eight available patch bundles (282 included inside 283) is archived in [rebuild/X96_282-290](../rebuild/X96_282-290/). All 46 file hashes were compared to the original ZIP entries before the source commit 0d87f0c931f27e76359430585a24c9685177b95e. No proprietary binaries, APKs, logs, photos or DEX are in that archive. An exact-parent rebuild still requires the user's original APK; this is not a complete normal source build.

## 2. Native source integration — gated on device validation

Do not pile a second binary patch onto 290 as a substitute for the requested source migration. First establish Android loader namespace compatibility and capture/lens-switch behavior on 290. Then create a separate candidate full-source folder derived from the checked-in 281 source:
- Recover 282/283 helper generation and source changes from their archived patch scripts. Port 287/288 DEX policy edits into the generator, retaining the actual 285/289 UW-only gate and shot-time lens identification. Port local289.c into native source and preserve the 283 global path elsewhere. Preserve ABI and marker semantics.
- Refactor guard290.c from binary trampoline form into a normal C compilation unit or include with explicit typed adapters to the actual x217gl.c functions; remove fixed addresses, manually added ELF segments, dynsym rewrites and hard-coded BSS offsets. Move original s/w/t JNI implementations behind wrappers and rename ER and NR implementations to internal functions, retaining the public ABI. Replace x217_base with scoped loader-based identity. Use Android NDK public libdl linkage and avoid unresolved outlined atomics; preserve 16 KiB alignment.
- Audit both library discovery directions: the existing tbin/ergpu.h q_gbase/q_gsym also finds libx96cfa187.so by mapping/symbol scan and caches a function pointer. 290 did not replace that path. Prefer loader-based resolution and lifetime validation in the normal source rebuild.
- Separate short control operations from long GPU work, while retaining lifetime guarantees and safe mutual exclusion for shared mutable state. Keep UI calls nonblocking; do not simply hold the UI thread behind an entire ER/NR job. Record pending control requests and safely replay latest desired mode/sharpness state before its next use. The actual scheduling/lifetime design needs source tests and device verification.
- Compare exact 289/290 behavior against the clean source candidate: all lenses, all modes, real 50 MP buffers, row/column bit-exact host outputs, unchanged exposure and noise policies, native imports/relocations, ART checks and GPU fallback. Do not call the source port complete until it builds normally and passes device regression. Keep the original incremental archive immutable.

## 3. Lock contention — caller audit and tests

Source audit (the 290 changes do not modify these callers):
- [tbin/ergpu.h](../rebuild/X96_281/tbin/ergpu.h#L110-L149): q_gpu_run records the returned rc and increments GPU attempt/success counters. q_gpu_claim regards only rc==0 as success and changes q_gst to 3 on any failure. q_gpu_premerge likewise sets q_gdone only on success.
- [tbin/quad.c](../rebuild/X96_281/tbin/quad.c#L792-L845): if q_gpu_claim returns false, q_rem runs the ordinary CPU path, including QSC and remosaic passes. [tbin/merge.c](../rebuild/X96_281/tbin/merge.c#L1299-L1307) runs the CPU premerge passes when q_gdone is false. A -290 return before the GPU starts therefore does NOT by itself mean an unremosaiced image. It can increase latency; actual device fallback still needs testing.
- [native/cfa187.c](../rebuild/X96_281/native/cfa187.c#L313-L345): c212_run records the actual returned GPU rc in c212_gpu. A -290 is above the partial-write threshold (-1000), so it falls through to existing CPU chroma NR/highlight processing where enabled. The CPU path does NOT replicate GPU-only luma NLM or local WB/neutral operations; when neither CPU NR nor highlight processing is requested it returns immediately. Treat such a collision as degraded quality, not a full equivalent result. A future source candidate should log fallback per operation and either safely retry off the UI thread or explicitly report that the GPU-only effect was omitted. Do not treat partially written frames as an ordinary pre-write fallback.
- guard_s/w/t can also return -290 without performing their requested state change; a busy guard is not proof that requested mode/sharpness was applied. ER warm-up sets its once flag before calling the GPU and a failed warm-up can remain skipped. Audit these separately in the source migration.

Reproduced the original six Linux host checks (80 loader cycles + 160 concurrent lookup attempts) and added test_contention.py against actual guard290.c HOST_TEST wrappers: 64 forced ER and 64 forced NR collisions from four workers, all -290, no output buffer changes; both wrappers returned the stub success value after releasing the guard. This verifies the pre-write contract only, not actual remosaic or NR on Android.

Run from the archived X96_290 directory:
    cc -shared -fPIC -Wl,--build-id=sha1 -Wl,-soname,libgcastartup.so fake_gc.c -o libgcastartup.so
    cc -shared -fPIC -O2 -DHOST_TEST guard290.c -o guard290_host.so -ldl
    python3 test290.py
    python3 test_contention.py
    python3 test_check290_log.py
    python3 check290_log.py /path/to/fresh/x96.txt

Six parser tests passed. For fresh device logs, checker flags ER ergpu=rc,ms,ok/total even when the last rc overwrote an earlier failure, warm-up failures, guard-specific hook codes, and NR field n(24) (actual caller rc; n(0) can be stale on early guard exit). Exit 2 = incomplete coverage if no issues, 1 = observed issue, 0 = no observed issue with ER/NR telemetry. Exit 0 is NOT a capture acceptance certificate. Existing log counters can obscure individual collisions; missing telemetry does not establish no failure. Use a fresh log or --since-ms. Check resulting JPEGs and elapsed time. The 289 log supplied earlier has zero ER and NR reports; the checker returns incomplete coverage, correctly.

Device acceptance: real 50 MP ER main and tele while another shot processes, low-light shots with GPU NR enabled, then main/UW/tele/TC switching, GR1 ZSL/HDR+e and ER/GR3/12 MP regressions. Flag -290 through -293 and ER success/attempt mismatches. Compare CPU ER fallback (x96_ergpu252_off.txt) versus GPU under controlled framing/exposure, restore marker after test. Check no stale sharpness or lost mode changes.

## 4. Stripe correction scope — keep proven gate, measure other sensors first

Confirmed: local row/column correction in 285/289 intentionally targets ID4 UW GR1 8192x6144 only. The original 283 global column estimator remains for applicable main/tele/TC GR1 and ER paths; GR3/SR/12 MP are not changed. This is a limitation, not evidence that the same correction should be enabled indiscriminately. The existing validation used one UW RAW dump and indoor JPEG comparisons; no equivalent main/tele/TC row data is available in this review.

Collect matched static smooth-field and detailed daylight GR1 and ER shots on main, tele and TC, including native full-resolution RAW dumps and exposure/CFA/stride metadata. Test correction disabled versus enabled with x96_stripe283_off.txt, force restart as required, and distinguish pre/post correction dump order (GR after, ER before). Measure horizontal/vertical phase bias on held-out tiles, preservation of scene texture and clipped/black samples. Extend the local algorithm separately by sensor/mode only if measurements support it; no blind expansion to other sensors, no change to 289/290 while stabilizing lens switches. The screenshot's fourth note is truncated after the scope statement, so no unseen recommendation is assumed.
