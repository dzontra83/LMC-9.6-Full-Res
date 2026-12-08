# X96_280 — highlight priority in HDR+e too

Base: X96_279 (`../history/X96_279.md`).

## 279 on the phone (owner 14:53, log `ee84dcea`)

The switch works. On, with a lamp in view: −1.5. Off at 14:52:32: back to −0.5 at once, then the camera restart, and
the next shot at −0.5. Owner: "it's ok I would say... But shouldn't it work on HDR+e also?"

## Change (`patch280.py`)

- In HDR+e the 230/231 curve still gives no offset (0, as before).
- On the main (3) and tele (5), `ev278` now runs there too: −1.0 EV while a clipped light source is in the viewfinder.
- With no lamp, or the switch off, HDR+e is untouched.
- It logs the usual `X96_230/231 ZSL EV offset … x100=-100 viewfinder TET=0` line; TET 0 marks HDR+e.
- The light-source measurement uses GCam's 'raw' viewfinder frames, as in ZSL. If HDR+e gives us none, nothing
  changes; check that `X96_278 highlight priority ON` appears in HDR+e.

## Build

```
python3 patch280.py helper_gen.py      # 7cb668e1db76 -> 077976bb88b3
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_280.dex    # a4a519582bff
python3 test_279.py classes5_280.dex   # 17 PASS
python3 sysz_run.py build_x96_280.py rebuilt_174.apk XENIUS_X96_280_UNSIGNED.apk   # 97b1a6670d3f…
```
