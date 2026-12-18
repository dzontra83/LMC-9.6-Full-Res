# Xenius X96 407 — opt-in buffer release test

Exact base: X96_406 unsigned SHA256 09b13a19e2612291d33f42023d307b1137313458c2c20c3239e666d12b833d66.
New unsigned APK SHA256 a8e663be00456d796929caefb040013c42fda29dd3bd9ab278b215753f33f61a.
New classes5.dex SHA256 8dc2ee44286a69aafd79f5ba5f8eafb81e152b59ea0fa2d4514cd213e7a7e2d9.

## Change
Only six existing Dalvik code units at the entry of Lacquire.mg160 were restored from 404 (the original 356 flag check). No new methods, registers, branch targets, handlers, strings, libraries, UI or firmware changes. Experimental menu remains as 406. 404 temperature ON, ID3 GCam-first OFF, 329 gentle scheduling ON, all AF/processing defaults retained. Marker absent: 406 behavior. Marker present: existing 356 code attempts pool copy before closing original camera Image; keeps original if no available pool buffer or capacity insufficient. Original 356 README: archive/rebuild/X96_356/README356.md in dzontra83/LMC-9.6-Full-Res main. The png wrapper caches timestamp/format/geometry and closes idempotently; X96F uses the copied ByteBuffer. Runtime buffer geometry, ownership, native consumption and image integrity still need validation. Pool memory may remain resident across processing; 17 x 8192 x 6144 x 2 = ~1.59 GiB nominal, actual strides may differ. Do not take rapid shots before their integrity and memory behavior are verified. The 393 held counter tracks wrappers, not necessarily the physical HAL images when staging is active; do not infer early next-shot readiness solely from 356 staging logs.

## Baseline data
406 GR1 329 ON 5 captures: first pick mean ~1.06 s, last pick ~2.12 s, largest preview result gap ~1.71 s, held=0 ~9.0 s. 329 OFF (3 shots) ~0.60 / 2.32 / 2.11 / 9.34 s, respectively. 17 picks each, differing exposure conditions, not a tightly controlled A/B. Restore 329 before testing 356.

## Runtime
Sign 407 with same signing procedure as 406 and install. Remove gentle329 override. First validate one open/capture with marker absent. Then activate:
    rm -f /sdcard/Download/x96_gentle329_off.txt
    touch /sdcard/Download/x96_stage356_on.txt
    am force-stop org.codeaurora.snapcam
Test 50 MP GR1 35 mm, stationary scene, 17 frames, single shot. Wait until JPEG is saved; inspect JPEG dimensions, color, detail and integrity before more shots. Send x96.txt, optionally screen recording, and read-only memory trace:
    su -c 'sh /sdcard/Download/X96_407_MemoryTrace.sh'
Run the script before opening camera and use its 65s window. Output x96mem407_PID.txt. Root is used only to read process memory counters; no probes installed, no system properties changed, no SELinux/firmware changes. Verify staged log count, fallback count, camera process PID, memory, preview gaps, 17 picks, final file. If camera errors, stop testing, restore marker OFF, collect logs before rerunning:
    rm -f /sdcard/Download/x96_stage356_on.txt
    am force-stop org.codeaurora.snapcam
Marker check is cached per process, thus restart required. Next stages need evidence before changing queue safety or frame pacing.

## Reproduce
python3 build407.py XENIUS_X96_406_UNSIGNED.apk XENIUS_X96_407_UNSIGNED.apk
Host checks passed: fixed edit range, DEX checksums and table/offset equality, unchanged method disassembly, CRC, entry equality and alignment across all 2565 entries. Package unsigned; no ART runtime verifier or local camera available.
