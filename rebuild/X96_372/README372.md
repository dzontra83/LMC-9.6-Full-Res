# X96_372 — ZSL without the ring: only the "you can move the phone" toast

Exact parent: X96_371 (APK `8cf3778b…8f73`). Only `classes6.dex` changes, edited in place (same size, 46 bytes).

## Why
Owner 2026-12-15: users can't tell ZSL (HDR+) from HDR+e because both show the progress ring; "maybe even remove it,
just keep the you can move the phone". X96_358 drew the photo-mode ring itself in ZSL (GCam shows none there).

## Now
- **ZSL (HDR+)**: no ring. X96_365's toast "Captured - you can move the phone" still shows when GCam has its frames.
- **HDR+e**: unchanged, GCam's own ring with 358's 50 MP frames counted in.
- `x96_ring_zsl_on.txt` in Download (restart the app): the ZSL ring comes back as in 358–371.
- `x96_ring358_off.txt` is gone (its string became the new switch's name).

## Change (`set_progress.create`)
| pc | X96_371 | X96_372 |
|---|---|---|
| 29–38 | `if (flag154("x96_ring358_off.txt")) return null` | 10 × nop |
| 55–76 | log "X96_358 progress: HDR+, ring over N frames" | `if (!flag154("x96_ring_zsl_on.txt")) return null`, 12 × nop |
| 77–82 | `return new Ring(frames)` | unchanged |

String `x96_ring358_off.txt` → `x96_ring_zsl_on.txt` (19 characters, same place in the sorted string table).
classes6 carries line info and annotations that reloc306 doesn't rebuild, so this build edits in place instead.
`create` returning null is the path `x96_ring358_off.txt` used before.

## Checks
- `python3 build372.py XENIUS_X96_371_UNSIGNED.apk XENIUS_X96_372_UNSIGNED.apk`: only the string and the two pc ranges
  differ (plus checksum / signature); APK CRC, byte equality, alignment PASS; disassembly read.
- tyck / outsck / dexlayck / refck on classes6: 0 problems (81 methods).
- classes6 SHA256 `079070138b1abf9614f8e96239d6bc28857d473f8cc92d4913eb3b3f2340f169`
- APK SHA256 `6cc24c89627ed4a83ef25f48c2f9cd0f9bebe069719665e003c824b6ff05bb46` (unsigned)
