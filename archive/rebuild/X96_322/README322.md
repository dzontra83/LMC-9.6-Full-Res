# X96_322 — opt-in `session.uiSwitch_state = 0` (stock Photo value)

Parent: exact X96_321 (`e8c5d026…d435`). Only classes5.dex changes.

## Owner results (2026-12-11 20:01, no log)
- Item 8 alone (320, no `scenery.subfunction`): **best — one spike**.
- Item 9 alone (321, stock-like AF): terrible → our dark AF machinery (136/152/227) helps; keep it.
- 8 + 9: still spiking a lot.

## Stock Photo vs our session keys (VivoCamera.apk c5/h.m)
| key | ours | stock Photo |
|---|---|---|
| `scenery.subfunction` | 5 | not sent (only Landscape module high-res path / AI agent) → 320 |
| `session.uiSwitch_state` | 2 | **0** (bit mask, only video modules change it; always sent) → 322 |
| `echo.mode` | 2 | 2 when preview reference is supported — same |
| `is_ProRaw_on` | 2 | not sent (Pro/RAW modes only) — kept, likely needed for full-size RAW |

## What (Experimental item 10 / `Download/x96_ui0322_on.txt`)
`acquire.apply` sends `uiSwitch_state = 0` in session + preview requests. Stills unchanged. Menu item 10 + marker153.

Checks: methods equal; only apply, two X96E onClick, marker153 changed; branches; tyck 0; disassembly read; reproducible.
- classes5 `c34208c48ea91f6b7315b27fa1259940042047ac6c6e69b99c2e90cabc15d4f2`
- APK (unsigned) `efdb02af6ef49572429c74884ae75d5895a5ec52c1dfc5680bf36c3319f9545d`
