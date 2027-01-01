# X96_533: sliders for the look, live in the viewfinder

**Dies when the lens changes, or another app comes, while the card is open: use 534.**

Asked for on 1 January 2027, after Ray's sliders: "Could you build it with a button here, and then it pops up, but not hurting the screen, to see the picture, and what we are changing".

**Credit:** sliders that change the look live in the viewfinder are an idea of **Ray**, the camera app by **Jacob**; the choice of the values, their order and the scale from -10 to +10 follow it. Nothing of its code is in here: formulas, shader and card are our own.

**What is seen.** A round button (half light, half dark) at the bottom left of the viewfinder, level with "1x"; if the lens buttons stand on the left, it goes to the right. A tap opens a card under the shutter button. It covers the modes and the round buttons below; the whole viewfinder and the shutter stay free, so photos can be taken while it is open. Five values, one slider for the chosen one, -10 to +10 in half steps: contrast, shadows, saturation, vibrance, tint (+ magenta, - green). Two quick taps on the slider: 0. Reset: all 0. Closes with the button, "back", a video mode or when another app comes to the front. A dot on the button: something is set. The values stay until they are changed, also when the app is closed.

**What it does.** The same formula in three places: the viewfinder's shader (X96Lut492, which so far only ran for FILTERS and now also runs for the sliders alone), the small still between two lenses, and the finished photo before its JPEG is made (`native/look533.c`, four threads), after the haze step 519. SR, GR1 and GR3 all pass there. A LUT comes after the sliders in both. A photo gets the values that stood when the shutter was pressed.
One factor per pixel for contrast and shadows, so colours do not turn and no colour runs over its end; saturation never cuts off; grey stays grey but for tint; black stays black, white stays white.

**All at 0 = 532**: the viewfinder step does not start (without FILTERS), the photo is not touched, the library is not even loaded.

**Off:** `x96_look533_off.txt` in Download, then start the app again: no button, nothing set.

**Log:** `X96_533 button is there; sliders: ...`, `X96_533 sliders: ...` when a finger leaves the slider, `X96_533 in the photo: Contrast +2.0; 6120 of 6120 rows, .. ms`.

**On the phone**, 1 Jan 09:55: "533 is working", and the crash named above.

**Not known before he tried it:** how smooth the viewfinder stays (492 took about 3.5 ms a picture), how long the step takes on 50 MP (142 ms on one core of the desk), whether GCam's layout puts the button where the screenshot says. The viewfinder is not the photo: the same change is put on two pictures that are not quite alike. Clarity and dehaze are not in it.

## Files
- `build533.py`, `patch533.py`: 532's classes5 and classes4. `smali/` is made from `java/src` by `java/build.sh` (javac, then `tools/dex/java2smali.py`, new: class files to smali without D8).
- `native/`: the step on the photo; `build.sh` makes the same library every time.
- `verify533.py A B`: the package against 532, on the phone model. `test/colour533.py B`: photo, viewfinder shader (Mesa), still and the finished ARM code against each other, at most 1 of 255 apart. `java/test/run533.sh SCREENSHOT OUT`: button and card drawn on a screenshot, every touch. `tools/dex/test/javack.py SOME.dex`: the translator.
