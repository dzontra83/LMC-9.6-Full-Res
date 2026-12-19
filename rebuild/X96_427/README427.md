# X96_427 — the 50 MP button follows the DCG profile

Parent: X96_426 unsigned APK `e0d0eb94…` (classes5 `83c6290f…`). Output: APK `9ac09c57…`, classes5 `6911585f…`.
Only `Lacquire;->pf()` changes (registers 4 → 10; all new code inside its existing try).

## Why

426 shot 12 MP on P2 but left `pref_capture_resolution` at `'1'`, so GCam's own button in the viewfinder still read
50 MP.

## What

Inside `pf()`:

- P2 selected (426 not switched off) and the button at 50 MP → save `x96_p1_capres426 = '1'`, set the button to 12 MP
  (`pref_capture_resolution = '0'`), commit.
- Not on P2 (or 426 switched off) and `x96_p1_capres426 == '1'` → button back to 50 MP, saved flag cleared, commit.

`putString` goes through reflection (no new method IDs); `edit()` / `commit()` are direct. The commit re-enters
`onSharedPreferenceChanged` → `chk()` → `pf()`, which then has nothing to write. `chk()` restarts the camera on the
resolution change as before, so the icon and the session agree. If you left the button at 12 MP on P1, nothing is
saved and nothing is restored. Tapping the button to 50 MP while on P2 snaps it back to 12 MP.

## Host checks (2026-12-19)

Reproducible. Every other method identical to 426. tyck / outsck / dexlayck / refck: 0 problems. `verify427.py`
runs `pf()` with a fake SharedPreferences through 9 profile / button / switch steps, including the re-entry after each
commit (at most one commit per switch, no loop).
