# Consistency plan, step 1: the test set (owner checklist)

Goal: the same scene in GR1, GR3 and ER gives the same exposure, brightness and colour (see
[CONSISTENCY_PLAN](CONSISTENCY_PLAN.md)). This set measures today's differences. Nothing in the app changes.

## Before you start
- Build 311. Phone on a tripod (or firmly propped). Don't touch framing within a scene.
- Delete `Download/x96.txt` so the log holds only this session.
- EV slider at 0, no zoom, no manual ISO/shutter, Experimental switches as you normally use them.
- Leave ~2 s after each shot (focus/AE settle) and use the on-screen shutter, not the volume key.
- Mode order inside a scene doesn't matter; the script reads the mode from the file name and pairs each JPEG with
  the log by time.

## Scenes and shots
Main camera, every scene: **GR1, GR3, ER, each in ZSL and in HDR+e = 6 shots.**

| Scene | What | Main | UW + tele |
|---|---|---|---|
| `day` | Outdoors in daylight, with sky and shadows (the roof view is fine) | 6 | GR1, GR3, ER in ZSL on each (6) |
| `indoor` | Lamp-lit room, normal evening light | 6 | GR1, GR3, ER in ZSL on each (6) |
| `night` | Dark: street at night or a room with one dim lamp | 6 | – |
| `flat` | A plain white/grey wall or a sheet of paper filling the whole frame, evenly lit, no shadows | 6 | GR1 ZSL on each (2) |

About 38 shots. If time is short, do main only (24 shots); UW/tele can follow.

Optional, at the end (AE guard / volume key): on main ZSL, point at something dark, then quickly at something
bright and shoot at once with the **volume key**; repeat with the on-screen shutter. Two pairs.

## What to send
- One zip per scene, named `day.zip`, `indoor.zip`, `night.zip`, `flat.zip` (+ `extra.zip` for the optional pairs).
- The single `Download/x96.txt` at the end.
- Optional: for `day` / `indoor`, say if there is a white or grey object in view and roughly where (e.g. "white
  door, left middle"). It becomes the colour reference patch.

## What I do with it
`tools/consistency/measure.py --log x96.txt day/ indoor/ night/ flat/` (the `flat` folder gets a `flat.txt`).
One table per scene, lens and ZSL/HDR+e, against GR1:
- exposure actually used (ET, ISO, digital gain, Bento frame, EV curve, HDR+e exposure ratio),
- brightness in EV, median, clipped highlights, crushed shadows,
- colour difference of the centre (or your reference patch) after matching brightness,
- corner colour cast on the flat target.

Targets: brightness within 1/6 EV, ET and ISO within 10% where no mode-specific reason exists, colour ΔE < 3,
no corner cast. Every difference outside these goes into the step 2/3 fix list.
