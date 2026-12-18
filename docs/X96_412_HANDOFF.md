# X96 412 handoff (2026-12-18)

Current baseline candidate: **412** = 410 + warm same-session 329 skip, default ON
(off: `/sdcard/Download/x96_warm411_off.txt`). Previous working baseline: **410**.
Sources, rebuild steps, bytecode findings, test results and rollback: `rebuild/X96_411_412/README.md`.

## Summary
- 410 ran the 329 "gentle first HDR+e" first-frame wait on every ID3 shot, not just the first of a
  session. Root cause (verified): since 406, ID3 GCam-first is hard-wired off, so `set_progress.put("burst")`
  returns null, `fire150` falls to 3354 and removes the `X96G329` session sentinel before checking it.
- 411 (opt-in) marks a session warm only after a 329 first frame arrived and the rest of the burst was
  submitted, clears it on capture failure / buffer lost / sequence abort / 366 stall paths, and skips the wait
  only for that exact session object. Cold start, lens change, reopen always keep the wait.
- 411 device test passed: warm shots skipped the wait, a lost frame correctly re-enabled protection,
  all shots 17/17 frames, images clean at 100%.
- 412 differs from 411 only in the marker (`x96_warm411_off.txt`, inverted test) and the build-info string.

## Earlier work in this session
- 405 readiness gate: two failed builds (missing try entry; VerifyError from a reused register) — see
  `docs/X96_405_HANDOFF.md` on branch `x96-405-handoff` (PR #2, now stale vs main: predates 406–410).
- Native StreamInfo crash investigation status unchanged: see `archive/docs/X96_404_ROOT_CRASH_HANDOFF.md`.

## Constraints kept
No firmware changes, SELinux enforcing, no AF/OIS/AE/processing changes; 9+8, 410 AE guard, 404 thermal,
390 OFF on ID3, 356 OFF, 393 guards preserved.
