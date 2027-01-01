# X96_534: exposure and WB, and the crash with the open card

Owner, 1 January 2027, 09:55: "Add expo, WB also, 533 is working"; 09:56: "Occasionally crashes after lens switching, check this out also for new version" (two times `dispatchWindowVisibilityChanged`, once `dispatchDetachedFromWindow`, a null child in a ViewGroup). Parent: 533.

**The crash.** Only with the card open. Android walks through the children of a view by number, and counts them before. 533 took the card out of the screen from inside that walk, when the window went or the lens changed: the last number had no view any more. Now the card is only taken out by a message of its own, after everything else; 533's watch on the window is gone. The made-up phone of the desk test walked over a copy and could not see this; it now does as Android does, and 533 dies on it as in the report (`java/test/Crash534.java`).
New with it: the card stays open when the lens changes (the new screen gets it back if it comes within 5 s) and when another app was in front.
Also: an old screen that still waits for its button no longer keeps the new one from getting its own.

**Credit:** sliders that change the look live in the viewfinder are an idea of **Ray**, the camera app by **Jacob**; the choice of the values, their order and the scale from -10 to +10 follow it. Nothing of its code is in here: formulas, shader and card are our own.

**Exposure**, -10 to +10: in linear light x -> G x / (1 + (G - 1) x), G from 1/4 to 4. Two stops in the dark, less towards white, white stays white, nothing burns. It is put on the finished picture: burnt lamps do not come back with -10; GCam's own brightness slider changes what the camera takes.
**WB**, - colder, + warmer: red against blue 1.37 times either way, about from 2900 to 4000 K at the end; green stays (the rest is for tint). Fades out above three quarters of white, a lamp stays white. First in the order: WB, tint, exposure, shadows, contrast, saturation, vibrance.
**The card** has two rows, in Ray's order, with Reset as the fourth of the first row; the slider has the whole width. What 533 kept stays.

Off, log, all at 0: as in 533 (`x96_look533_off.txt`, lines `X96_533 ...`).

Files as in 533, with 534 in the names. `java/test/fake/` is the stricter phone. `verify534.py A B`, `test/colour534.py B`, `java/test/run534.sh SCREENSHOT OUT`.

Checked on the desk only. Not seen yet: the lenses changed with the card open on the real phone, and how smooth the viewfinder stays with seven values.
