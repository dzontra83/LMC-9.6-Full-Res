# Consistency measurement

`measure.py` is step 1 of [docs/CONSISTENCY_PLAN.md](../../docs/CONSISTENCY_PLAN.md): it measures, it changes nothing.
Owner shooting checklist: [docs/CONSISTENCY_TESTSET.md](../../docs/CONSISTENCY_TESTSET.md).

```sh
python3 measure.py --log x96.txt day/ indoor/ night/ flat/ --out report.md --csv shots.csv
```

- One directory per tripod scene; the directory name is the scene name. `flat.txt` in a directory marks a flat,
  evenly lit target (enables the corner colour-cast column). `roi.txt` with `x,y,w,h` (0..1) sets a grey/white
  reference patch for the colour comparison; default is the centre 20%.
- Mode comes from the file name (`_9.6-GR1`, `-GR3`, `-ER`, `-SR`; no suffix = 12 MP). Each JPEG is paired with the
  nearest `X96_150 BEGIN` (±2 s); the file-name time zone is detected from the log (`--tz` to force).
- From the log per shot: lens, ZSL/HDR+e, physical ET/ISO of the merged frames (`X96_163 EXIF_PHYSICAL`), GCam
  digital gain, Bento ultra-short frame, 230/231 EV curve value, HDR+e `FM_MATCH` ratio, AE guard, AWB gains.
- From the JPEG (decoded at 1/4 scale): brightness = log2 mean linear luminance (whole / centre half), median,
  % clipped (any channel ≥ 250), % shadow (luma < 16), grey-world R/G B/G, centre/ROI Lab, worst corner a*b* vs
  centre at matched brightness.
- Comparison is within (scene, lens, capture type) against `--ref` (GR1). Tolerances at the top of the script.

Tested on the 2026-12-11 stress-test shots (mixed scenes, so the numbers there mean nothing; it checks pairing and
parsing: 17 of 19 JPEGs paired, the 2 unpaired are 12 MP shots without a 50 MP generation). Needs numpy, Pillow.
