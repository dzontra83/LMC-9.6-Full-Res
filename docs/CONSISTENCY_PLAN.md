# Next project: consistent output across GR1, GR3 and ER (from 2026-12-11)

Goal (owner): the same scene shot in GR1, GR3 and ER should come out with the same exposure, shutter, ISO, brightness
and colour, in ZSL and HDR+e, day and night. "Know what I get when I press the shutter."
The image may still differ in detail/noise (that is what the modes are for), but NOT in exposure, tone or colour.

## Known sources of difference today (check each in the current build, 290)

- EV curves (230/231, applied in the AESP hook) and highlight priority 278 (-1 EV, HDR+e -1.3 EV): which modes and
  paths get them.
- Bento: forced in GR3 ZSL only (short frame); `x96_bento16_on197.txt` opt-in; GR1/ER/HDR+e off.
- UW exposure trade (283: up to 33.3 ms, ISO floor 50) is ZSL only.
- Frame counts and merge differ: GR1 Sabre merge 1, GR3 merge 3, ER = remosaic + merge 1.
- RAW format: GR3 quad RAW10, GR1 quad RAW16, ER remosaiced Bayer -> black/white levels and noise models differ.
- Colour: GR3 shows a cyan-green corner cast and a bluer sky vs GR1/ER (2026-12-10 10:27 roof shots, ISO 50,
  ~1/700 s: corner RGB GR3 133/148/155 vs GR1 142/146/156) -> lens shading map or AWB differs in the GR3 path.
- Sharpness: GR1 1.10/1.05/1.00 by ISO (UW 1.00), ER none of ours; noise: GR3 sky noise ~0.5x GR1.

## Plan

1. **Measure first, change nothing.** Fixed test set: tripod, same scene, each of GR1/GR3/ER x ZSL/HDR+e x
   day/indoor/night, main + UW + tele. Script (host, Python) that reads each JPEG's EXIF (ISO, exposure, frame count
   if logged) + the matching x96.txt lines (AE spec, curve, ev278, Bento, frames) and measures mean luminance of
   matched regions, highlight clipping %, shadow level, grey-patch RGB / white balance, corner-vs-centre colour.
   Output one table per scene. Tolerances to aim for: brightness within 1/6 EV, same ET and ISO (+-10%) when no
   mode-specific reason exists, WB difference < 3 delta E, no corner tint.
2. **One exposure policy for all three modes.** A single table keyed by scene brightness (viewfinder ET x ISO), with
   the same EV curve, highlight priority and Bento rule for every 50 MP mode; per-mode code only for real technical
   needs (RAW10 vs RAW16 range, frame count), documented.
3. **One colour pipeline.** Same AWB source, CCM and lens-shading map for all three; fix the GR3 corner cast.
4. **Then tone/noise.** Match tone curve and black level handling; keep detail/noise differences intentional.
5. Re-run the step-1 test set after every build; never ship a change that moves one mode without the others.

Rules unchanged: see `docs/X96_290_HANDOFF.md` (no binaries in git, colour corrections off by default, don't change
tele exposure unless asked, no blind builds).
