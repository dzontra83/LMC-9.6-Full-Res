# X96_325 — watchdog and still-request keys as Experimental switches

Parent: exact X96_324 (`ddc91de4…fac3`). Only classes5.dex changes.

## Why
The night HDR+e first-shot stall (and the older first-shot frame losses) is still unexplained. Lead: since 323 the
session and preview use stock Photo keys, but the 50 MP **still requests** (`fire150`, `warmInner282`) still send the
Landscape values `scenery.subfunction = 5`, `uiSwitch_state = 2`. The HAL may switch pipelines on the first still,
the heaviest moment being a long HDR+e burst.

## What (Experimental menu, now 6 items)
| # | Item | File in Download | Default |
|---|---|---|---|
| 5 | Stall watchdog OFF: no automatic camera restart (324) | `x96_wd324_off.txt` | unticked = watchdog ON (as 324) |
| 6 | Stock Photo keys on 50 MP stills: no scenery.subfunction, uiSwitch 0 (325) | `x96_stillkeys325_on.txt` | OFF |
- Item 6 on: still requests send `uiSwitch_state 0` and no `scenery.subfunction`; each burst logs
  `X96_325 still request: stock Photo keys (no scenery.subfunction, uiSwitch_state 0)`. Off: byte-identical behaviour to 324.
- Both names added to the marker153 whitelist, so the menu preference works (not only the txt file).
- Startup marker ends `…; X96_324 stall watchdog 5 s; X96_325 menu: watchdog off / still keys opt-in; NO WARMUP`.

## Test
1. Item 6 on, item 5 unticked. Several cold starts (force stop → open) and a night HDR+e first shot each time, then ZSL.
   Check: full-size 8192×6144 frames still arrive; JPEGs are 50 MP; count first-shot CAPTURE_FAILED/BUFFER_LOST and
   any `X96_324 STALL`. Compare with 324 (2 of 9 first bursts stalled; first shots often lost 1–6 frames).
2. If stills break with item 6 on (no RAW50, 12 MP fallback) → switch it off; the keys are needed for full size.

Checks: methods equal; only fire150, warmInner282, two X96E onClick, marker153 changed; branches; tyck 0; refck 0;
disassembly read; APK byte equality/alignment; reproducible.
- classes5 `c794f3d7706930985b6e90943bece798625c427325e997d7de055b9009b6463d`
- APK (unsigned) `45a74815d45b29a23e6a30c2e978648dea1540925fa000cc546d133a407e44ea`

## Result (owner, 2026-12-11, log d3305020): item 6 REJECTED
Three shots with item 6 on, all three `X96_324 STALL` → camera restart, no photo. After the still burst the HAL went
completely silent (no RAW frames, no failures, preview results stopped within ~50 ms) — the same picture as the
intermittent night stall. So the HAL's full-size still path needs `scenery.subfunction 5` / `uiSwitch_state 2` on the
still request; stock Photo keys there are not an option. The watchdog (item 5 unticked) caught all three correctly.
Since the intermittent stall also happened before 323 (log 8771d236, when session and stills both carried 5/2), the
key mismatch is not its cause. Keep item 6 OFF.
