# X96_326 — logging only: why does the camera window sometimes close right after entering?

Parent: exact X96_324 (`ddc91de4…fac3`). Only `acquire.apply` in classes5.dex changes. No capture, session, request,
AF or processing change.

## Why
Log 5f503b5b (2026-12-12 06:26): the camera UI was built twice 0.5 s apart before CameraActivity started, with no crash and
no process death — the first window closed by itself. x96.txt did not record why.

## What it logs
- `X96_326 UI build stack: [...]` at every UI build (next to `X96_144`): the Java call stack. `performLaunchActivity` =
  fresh window, `handleRelaunchActivity` = Android rebuilt it (configuration change), other = something else.
- `X96_326 UI built again within 4 s ...` when a UI build follows the previous one within 4 s, then a forced
  `X96_258 LOGCAT (quick re-create (X96_326); ...)` dump: this app's last 400 logcat lines (why the first window went).
- `X96_258 LOGCAT (activity onStop (X96_326); ...)` at every CameraActivity onStop (at most once per 5 s).
- Both dumps off with the existing `Download/x96_logcat258_off.txt`. Expect a larger x96.txt (~60 KB per dump).

## Test
Use the phone normally. When the app closes by itself on entry, open it again and send x96.txt.

Checks: methods equal; only acquire.apply changed; branches; tyck 0; refck 0; disassembly read; APK byte
equality/alignment; reproducible.
- classes5 `08f81bb49e193e481a5d8739a7b38134ea2cedd4cab311e3c5b19e48569520a2`
- APK (unsigned) `9f54b792c5964965feec47948a86c531d68cd80d8a5b852a329f6726d5e8d07b`
