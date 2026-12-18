# X96_337 — DCG ISO handling on by default, DCG top 3200

Parent: exact X96_336 (`cf3faa4d…cc4c5f`). Only `classes5.dex` changes (`X96V.pv` + marker string).

| | SHA256 |
|---|---|
| APK (unsigned) | `33ddda0c7aaba84b3f7797c853b924316db7fb47e1de8fa3790375a9da1ac962` |
| classes5.dex | `03ca034dbc7d47c8391760fecd54a534fefa6b19f50d14c1e0948bf345b77678` |

## 336 result (owner 2026-12-12 20:22)
- Floor works: plan 40.9 ms @ ISO 230 → delivered 23.5 ms @ 400 (refET 23495645, refISO 400). Owner: looks really
  similar to 335 (lamp beam still lavender in that framing: the beam clips in RAW even at GCam's plan).
- Night: plan ISO 5100 → asked 637 → delivered **ISO 3200 + post-RAW boost 3.46**. DCG analog top = 3200 (asked 400).

## What
- No txt switches for 335/336/337 any more (owner: "make everything default"). Still only when the request carries
  `vivo.control.forceSensorMode` (DCG XML), 12 MP, still capture, rear 3/4/5/9; normal 12 MP / 50 MP / front untouched.
- Plan > 3200 → ask 400 (3200) and `ET × plan / 3200`, at most 2 × ET.
  Log `X96_337 DCG_HIGH ET <old> -> <new>` then `X96_336 DCG_RANGE high ISO <plan> -> 3200`.
- Plan < 400 → as 336; 400..3200 → as 335.
- Lamp features 331–334 stay opt-in (judged not useful).

Checks: build asserts, tyck / refck / outsck / dexlayck 0 problems, disassembly read by hand.
