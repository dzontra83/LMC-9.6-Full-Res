# X96 443 — FullRes NIGHT_RGB snapshot experiment, 2026-12-19

Parent exact X96_442 unsigned APK, SHA256 48d57898324366c5d0ca8739a71b470eabb4bb1d977a6c97245085a26725b59a.
Parent classes5 SHA256 fc80d874bbc0ce6ee12ba98f02d9c92e342cb3bd9a9536c6c573e08d3deaaa2e.
Reference docs/X96_442_HANDOFF.md on x96-428-442.

Actual disassembly findings:
- freeze212() runs at fire150 CU1457 and can run again via bracket149 called at CU2259 (two direct branches CU308/465 or zsl186 CU380). Do not enqueue here.
- fire150 CU2263 is immediately after bracket149, before further memory wait/submission. Preserve frozen ISO and ET, lens ID and X96GEN150 in invocation-local v16..19.
- fire150 CU3788 is after captureBurst submission or deferred scheduling, common to the existing successful paths. Publish once there, with last-generation duplicate guard. Do not change existing burst ordering.
- crg212 takes RGB pointer and dimensions but no verified capture ID. Consume FIFO only for RGB above 20MP; record generation from the queue, not independently obtained from RGB. Lens gate and ISO/ET reads only in NIGHT_RGB use the local saved array. Keep legacy X96SVISO212/X96SVET251 unchanged for other consumers.
- ConcurrentLinkedQueue methods already exist; ArrayList remove(index) does not. Queue initialization uses Properties.putIfAbsent.
- At most four pending entries under serialized producer assumption; age <=60 seconds. Do not silently drop oldest when overflow or stale: quarantine the queue until process restart. Smaller RGB while pending also quarantines to avoid consuming a potentially unrelated result. Do not clear on clear150 because begin150 calls that method before each shot and the timing of hdr_processing relative to captures has not been established.
- Known limitations: FIFO only, no independent capture identity on RGB side. Cancellation/missed output within 60s and out-of-order completion could still mispair. Push/pop logs alone cannot prove correct pairing; compare with shot sequence, JPEGs and existing BEGIN/PLAN/FIRE/RGB timing. Delayed scheduling is not proof of successful HAL submission. 12MP/DCG not changed intentionally. Overflow guard assumes single producer; validate runtime. No noise-coefficient changes. Off marker checked via flag154; restart app when toggled. Actual device/ART verification pending. This is a test build, not a validated release.

Build (Python 3):
    python3 build443.py XENIUS_X96_442_UNSIGNED.apk XENIUS_X96_443_UNSIGNED.apk

Static verification: exact parent APK + DEX hashes, unchanged type/field/proto/method tables, all 249 method bodies checked, changes limited to fire150/crg212 + build marker. DEX SHA1/Adler32 checked. Archive CRC, alignment and uncompressed entry equality checked for all 2566 entries. Only classes5.dex changed. No APK signature added. No firmware, HAL or root changes.

Device test:
1. Sign as usual, install; delete Download/x96_nightsnap443_off.txt if present and force-stop app.
2. GR1 main 50 MP: one dim-scene shot, wait for completion.
3. GR1 main 50 MP: two quick shots, alter light significantly between them. Wait until complete.
4. Repeat with main->tele soft switch if marker x96_lens430_on.txt is already used; preserve other settings.
5. Upload x96.txt and JPEGs (or report shot order), check exactly one push and pop per shot, NIGHT_RGB viewfinderISO and existing timestamps; look for fallback/duplicate/invalid, crashes or HDR+ errors.
6. Off comparison: create Download/x96_nightsnap443_off.txt, force-stop app and repeat. Delete marker and restart to re-enable.
