# X96 393 experimental buffer pacing on 392

The 392 main run showed 61 maxImages exceptions in 10 shots. GR1 mapped 108/110 and GR3 mapped 110/110. Both second shots first hit maxImages after ten new arrivals following a 22-frame shot. The reader allows 32 acquisitions. The experiment tests whether earlier shots retain wrapper-backed images through the next burst.

## What changes

For ordinary GR3 and GR1 return paths, mg160 records the underlying Lpng sensor timestamp in a concurrent map. LX96R and LX96F remove it after the existing k=0 close returns. Matching X96_393 WRAP and CLOSE log lines give wrapper lifetime. Match to the earlier RAW50 frame for arrival-to-close timing. The map holds only boxed timestamps. A reader identity hash scopes the count. This is an estimate, excluding pending images, non-wrapper paths, and callback work after close. It does not measure native deallocation. No early close or extra pixel copy. GR1 retains HAL stride, GR3 packs through the native buffer path. Neither has a verified independent lifetime.

Standard main auto and ID5 tele shutter presses still pass the existing 358 gate first. If held plus the previous frame plan exceeds 30, queue the press on the existing 100 ms delayed-click path. For a 22-frame plan, resume at 8 or fewer held. For 17, resume at 13 or fewer. Recheck session and view state, skip main AE sampling on tele. Allow up to 8.5 seconds under pressure before the existing timeout release, subject to UI scheduling. Normal main AE delay stays 2.5 seconds. The threshold reserves two slots and is experimental. Changes of frame count between shots, delayed callbacks and unwrapped inputs can make this estimate inaccurate.

On the observed maxImages (32) callback message for the current reader and generation, log pressure and memory without the 400-line logcat dump. While flagged, poll for an existing image every 40 ms instead of submitting a replacement burst, with an 8 second effective wait bound per missing input. Successful acquisition on the active reader clears the flag. The old retry code remains for other cases. No change to native capture settings, merge fixes, GPU scheduling, movement cue logic or AF. The original ID5 fallback is still present. Pressure handling can delay the shutter. It is not a guarantee against missing frames.

## On-device validation

Sign as usual and repeat five main GR1 and five main GR3 shots with the same 20 ZSL + 2 plan. Repeat tele at 17 if possible. Compare press to BEGIN, WRAP/CLOSE, shutter queued, maxImages, acquisition resumed, RETRY, FRAME_MAP, NO_MATCH, JOIN_MISS, stand-ins and EXIF references. Watch for missing close events or repeated timeout releases. The AE guard messages share the same delayed-click path. Use x96_pressure393_off.txt in Download and restart for a control with telemetry still enabled. Reinstall 392 for the exact baseline.

## Host reproduction

Python 3.11+ from extracted root, with original unsigned 392

    python3 -I rebuild/X96_393/build393.py XENIUS_X96_392_UNSIGNED.apk XENIUS_X96_393_UNSIGNED.apk
    python3 -I rebuild/X96_393/verify393.py XENIUS_X96_392_UNSIGNED.apk XENIUS_X96_393_UNSIGNED.apk

The tests exercise generated instructions with mocked objects and clocks. They include the older 390/391 ordering and cue replays. They do not simulate Android scheduling, driver memory, actual GCam callbacks or image quality.
