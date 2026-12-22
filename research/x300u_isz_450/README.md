# X300 Ultra — in-sensor zoom (ISZ) tests 450–450d and the 449d probe (dead end, 2026-12-22)

Goal: 2x in-sensor zoom (crop of the 200 MP sensor's centre) on the **50 MP quad Bayer** stream, so GR1 keeps
remosaicing in GCam. Remosaiced ISZ modes are not wanted (GCam does the remosaic).

Mode numbers for `vivo.control.forceSensorMode` (X300U community list, owner 2026-12-21), quad Bayer 2x ISZ:
camera 4 (14 mm) **21**, camera 3 (35 mm) **10**, camera 5 (85 mm) **5**. Tele also has 6 (4x remosaiced), 7 (4x
quad-quad), 31 (2x remosaiced). The list says the key works as a **session** key, not a request key.

| Build | Change (classes5, on 449d) | Owner result |
|---|---|---|
| 449d | 449c + `Lx96probe;` in classes8: dumps all characteristics of cameras 3/4/5/9 once per start (`X96_450` lines) | see probe below |
| 450 | tele session mode 31 / 6 (remosaiced) | wrong approach (remosaiced) |
| 450b | session mode 10 / 21 / 5 with `x96_isz450_on.txt` | viewfinder 2x, **photos at the optical range** |
| 450c | + the 50 MP still requests carry the same mode (fire150 normally sends 3 / 1 / 4) | photos still optical |
| 450d | + request key removed (session only) | photos **pink** and optical |

Conclusion: the 50 MP high-resolution path (`key40` / `ai_highresolution`) picks its own full readout and overrides
the session sensor mode. A working version would need a RAW stream at the ISZ mode's own size without the
high-resolution key; the size per mode is not known (the other app's RAW size per mode was asked for, not answered).
None of this is in the current build.

## 449d probe (characteristics)
- Main and tele are 200 MP sensors: main 16320×12256, tele 16320×12288. `binningFactor` 2×2; default pixel array
  4080×3064 / 4080×3072.
- Stream use case 6 (CROPPED_RAW) is advertised; no ULTRA_HIGH_RESOLUTION capability, no maximum-resolution stream map,
  no vendor keys in `getKeys()`.
- UW 50 MP speed: 33 ms per frame at the sensor. The HAL hands frames over in batches (~0.5 s latency). A whole shot
  takes UW 2.7 s, main 2.25 s, tele 2.4 s, so the UW is not slower in a way worth fixing (the 447 handoff's
  225–245 ms frame interval was the delivery cadence, not the sensor).

Scripts: `temp450*.py` (reloc306 patches, same toolchain as `rebuild/X96_448`), `mkzoom449d.py` (classes8 with the
probe). Hashes: `SHA256SUMS.txt`.
