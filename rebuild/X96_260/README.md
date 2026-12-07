# X96_260 — memory guard for 50 MP bursts (no more low-memory kills)

Base: X96_259 (`../history/X96_259.md`). Owner 17:29, log z29.

## What 259 showed

- Android's exit record: the app was killed with **reason=3 (LOW_MEMORY)** at 17:16 and at 17:26.
- Free memory at the start of a 50 MP shot is ~3.4–5.1 GB when the phone is idle, but 1.0–2.4 GB when a shot starts
  while the previous one is still processing. Then the 50 MP reader fills (`maxImages (32) has already been acquired`),
  free memory falls to 110–480 MB, and the app is killed. Both kills were 20-frame HDR+e shots taken right after
  another shot (17:26: GR1, 1047 MB free at the shutter).

## Change (helper only, `patch260.py`)

- `cap260`: the HDR+e frame count (GCam's max payload frames, decided at the shutter, so GCam's plan and our 50 MP
  burst stay the same size) is capped by free memory: below 3000 MB → 12, below 2000 MB → 8, else unchanged. The merge
  always stays on. Log: `X96_260 MEM avail=… MB: HDR+e frames 20 -> 12`.
- `wait260`: at every 50 MP burst, while free memory is below 1500 MB, wait (100 ms steps, at most 3 s) for the
  previous shot to give memory back. Log: `X96_260 MEM wait N ms for the previous shot: avail A -> B MB`.
- `Download/x96_memguard260_off.txt` turns both off. ZSL frame counts are not changed.

## Tests

`test_260.py` 13/13 (meminfo, caps at 4000 / 2900 / 1900 / 2500 MB, small plans kept, off marker, unreadable memory,
wait until 1500 MB, 3 s limit); 209 / 237 / 241 / 243 / 245 / 255 / 257 / 258 / 259 pass; `tyck` / `refck` 221
methods, 0 problems.

## Build

- `python3 patch260.py helper_gen.py` (259 `de01176f05f3…` → `2769a461a2cc…`),
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_260.dex` → `e44ff45a6c97…`.
- libx96cfa187 `0bb3477c8593…`, libtbin `03d68ab9c6f3…` (unchanged).
- `python3 sysz_run.py build_x96_260.py rebuilt_174.apk XENIUS_X96_260_UNSIGNED.apk`
  → SHA-256 f02b3ec22716a3b48e7b54317234efeeb3dbef731997cdb245882f88d853aeaa (unsigned).

## Owner test

Shoot quickly in a row, including HDR+e (bright scenes) in ER and GR1, as in z28 / z29. Expect `X96_260` lines on the
quick shots and no restarts. If the app still dies, the next start logs `X96_259 LAST EXIT` with the reason.
