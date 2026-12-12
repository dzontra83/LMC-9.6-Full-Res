# X96_329 — gentle first HDR+e burst by default (per camera session)

Built from exact X96_326 (`9f54b792…d07b`, the parent of 328), so 328's menu item leaves no dead code. Only
classes5.dex changes (fire150, X96C.result150).

## Why
First-shot HDR+e stall (HAL silent on the first long full-size burst after opening; ~2 of 9 first bursts before).
328 (opt-in split) on device, log cb99c138 (contains 3bd46a79): 6 split HDR+e bursts, 5 of them the first shot
2–3 s after opening, **0 stalls**, 20/20 frames to GCam each time, no errors. Cost: ~1.1 s between the first and the
second frame (normally 50–190 ms). Owner: make it default, remove it from Experimental.

## What
- The **first HDR+ Enhanced burst (2+ requests) of each CameraCaptureSession** sends its first request alone; the
  rest is sent by `X96C.result150` when that result arrives (328 code). The session is remembered in System property
  `X96G329`, so later HDR+e shots of the same session are unchanged (no extra second). A new session (camera reopen,
  lens change, restart) splits its first HDR+e burst again.
- The watchdog heartbeat is cleared when the rest is sent, so a stall of the rest is still caught.
- Off switch, not in the menu: `Download/x96_gentle329_off.txt`. Experimental menu = 326's 4 items.
- Logs: `X96_329 gentle HDR+e (first of this session): first frame alone, rest after its result`,
  `X96_329 rest of burst submitted`. Marker ends `…; X96_329 gentle first HDR+e per session; NO WARMUP`.

## Test
Normal use. First HDR+e after opening: the two X96_329 lines and 20/20 frames; second HDR+e: no X96_329 line and the
usual fast frame spacing. Watch for `X96_324 STALL`.

Checks: methods equal; only fire150 and X96C.result150 changed; branches; outs (build assert + outsck 0); tyck 0;
refck 0; disassembly read; APK byte equality/alignment; reproducible.
- classes5 `717f15c1107f3f591fad254243981c849d43ebfdb879340ad1a19c0b9fef6170`
- APK (unsigned) `acb48d2a3f8525f96752982438a667dc4073c3e0b387f71d23b489331cfdb366`
