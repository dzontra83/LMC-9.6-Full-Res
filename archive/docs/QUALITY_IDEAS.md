# Image-quality and highlight ideas (research 2026-12-11)

Ranked by gain vs effort for this port. Nothing here is built yet except where noted.

## Highlights
1. **Scene-dependent ZSL underexposure.** Today ZSL uses a fixed −0.3 EV curve (230/231). Clipped highlights cannot
   be recovered, while the extra shadow noise of a darker burst is what the merge removes (Pixel HDR+ design). Idea:
   measure clipping in the viewfinder (ZSL/RAW stats) and go to −0.7…−1.3 EV only when highlights clip, 0…−0.3 otherwise.
   Medium effort (DEX, existing 230/231 hook). Measurable with tools/consistency (clip %).
2. **Keep GCam's short+long brackets in HDR+e.** GCam already plans two-group brackets (`X96_149 BRACKET short… long…`);
   Pixel's "HDR+ with bracketing" uses the short frame as reference (highlights) and long frames for shadows. 312 keeps
   GCam's single plans; check that brackets are never replaced by the fallback in bright scenes.
3. **Ultra HDR output.** Our JPEGs carry no gain map (checked 2026-12-11: no `hdrgm`, only main + thumbnail). An Ultra
   HDR JPEG keeps highlight range for HDR screens. Check whether LMC 9.6 exposes GCam's Ultra HDR option on this port.
4. **Sensor high-bit-depth modes (bigger project).** RawR's X300U profile has 12 MP RAW16 "D" modes
   (`vivo.control.forceSensorMode` 23/17/19) with black 1024 / white 8712 (16383 on 85 mm) — far more range than the
   10-bit 64/1023 of the 50 MP stream. The LYT-901 main sensor has DCG-HDR + HF-HDR and a 12-bit ADC. A "DR mode" at
   12 MP for night city lights / backlight could beat 50 MP there. Ask Ed what the D modes are (DCG-fused?).
5. Bento ultra-short frame: exists (forced in GR3 ZSL). Could be enabled for GR1 only when the viewfinder clips.

## Detail / noise
6. **Quad gain field + PDAF disparity on main** (from RawR `docs/vivo-fullres.md`): main quad pixels differ up to
   ±11 % towards the corners (per-position gain field), and out of focus the halves of each 2×2 on-chip-lens block see a
   shifted image, which a remosaic turns into blocky 4-px bands along soft edges. RawR corrects both
   (`imaging/QuadGainField.h`, `imaging/QuadDisparity.h`). We only correct UW stripes (285/289). Medium–large native work;
   RawR is GPL-licensed: reimplement from the description, or agree with Ed.
7. **Night: motion-metered long frames.** 314 is a manual 500 ms switch. Night Sight lengthens frames to 333 ms hand-held
   when motion is low and up to 1 s on a tripod, with fewer frames on a tripod. Next: read gyro/scene motion to choose
   ET automatically (needs our own sensor listener or GCam's gyro client API).
8. More HDR+e frames in low light (20 → 25–30): cleaner, not brighter; longer capture.

## Sources
- Google Research, "HDR+ with Bracketing on Pixel Phones" (2021)
- Google Research, "Night Sight: Seeing in the Dark on Pixel Phones" (2018); Liba et al. 2019
- Durand/MIT computational photography book, ch. 10 (burst HDR asymmetry)
- Sony LYT-901 coverage (PetaPixel, Android Authority, Beebom, 2025)
- RawR source: `app/src/main/cpp/camera/profiles/vivo_x300_ultra.json`, `docs/vivo-fullres.md`
