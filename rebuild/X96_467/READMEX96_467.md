# X96_467 — Experimental menu gone, real log on / off, less waiting

Parent **X96_466**. Owner (24 Dec, after the audit of 466): "clear everything from experimental, then log to be on/off for real, and let's see for speed".

## Change
| | 466 | 467 |
|---|---|---|
| Experimental button (50 MP mode menu) | 9 ticks, 6 of them without effect | gone; `X96E` and the settings behind it removed. The files in Download still work |
| Log button | without effect; "off" still wrote | `Log: On` / `Log: Off`, setting `x96_log_level` 1 / 0. Off = nothing written, no logcat, no diagnostics |
| vivo key 40 | written and 200 ms waited at every step, also on the main thread | written and waited only if the value changes; main thread never waits; kept while the screen is rebuilt (lens switch) |
| leaving the app | 200 ms + logcat (105, up to 185 ms) on the main thread | nothing on the main thread, logcat from its own thread |
| 50 MP <-> DCG button | 300 ms pause after the settings are saved | no pause |
| normal 50 MP burst | 9 frames, GCam's own 2, then 8 | 17 frames, then GCam's 2 |
| "Captured - you can move the phone" | when GCam has taken the last frame | when the last frame is in |

Waits by step (interpreter, ms; 466 -> 467): app start 50 MP 600 -> 200, DCG 400 -> 0; lens switch 50 MP 800 -> 0, DCG 400 -> 0; back in the app 50 MP
600 -> about 110. Measured on 466 (logs of 23 / 24 Dec): lens switch 1194 ms in 50 MP, 1030 in DCG; burst 1102 ms by day, 533 possible.

## Details
- `X96Key.set(value, wait)`: reads key 40, writes if it differs or if our last value was another one (a read-back can be stale, X96_001), then camera threads
  wait for what is left of 200 ms since the change. Other steps find the right value and go on. The next camera opens 150 ms after the stop at the
  earliest: the old one is closed 40-66 ms after the switch (5 of 5 in the logs); if an open came too early, GCam tries again after 200 ms.
  That the value may simply stay at 1 while cameras close and open: P151K1 (Nov), process 4461, two good 50 MP photos without any write.
- Front camera from 50 MP: key goes to 0 and waits, as before.
- Burst: `whole467` decides in `fire150`. 9 at once as before: HDR+ Enhanced; first shot after opening on 14 / 200 mm (no 418 there, 2 of 170 frames
  lost on such shots); a lens that lost a frame, until the app restarts. Low memory (347), lost-frame retry (179), long manual shutter: unchanged.
- classes2 `Lldx;->b`: GCam waits up to 2000 ms (was 500) for each of its own two frames. They are only triggers in 50 MP, but now come after our burst;
  from about 1/8 s on 500 ms would not be enough and GCam would drop them.
- `dg` keeps running with the log off: it also sets the per-ISO sharpness of the 50 MP merge (`sh219`).

Off (empty files in Download, then close the app): `x96_wait467_off.txt` = all waits as in 466, `x96_burst467_off.txt` = burst as in 466.
XML unchanged (`Test_10_for_462.xml`); it holds `x96_log_level` 1, so loading it switches the log on again.

```sh
python3 build467.py XENIUS_X96_466_UNSIGNED.apk XENIUS_X96_467_UNSIGNED.apk apktool.jar        # JDK + apktool 2.12.1 (its smali)
javac -cp apktool.jar -d cls Asm.java && unzip -p XENIUS_X96_467_UNSIGNED.apk classes5.dex > c5.dex && java -cp apktool.jar:cls Asm d c5.dex s
python3 verify467.py s            # parent: same with the classes5 of 466, then: verify467.py s466 parent
```
Reproducible. classes5 is taken apart and put together with smali now (249 methods of 466 come back identical); only classes2 and classes5 differ.
`verify467.py` runs the built code on a small model of the phone (74 checks: 4 lenses, dark, lost frames, low memory, manual shutter, key 40, two
threads at once, log, menu, restart); with 466 it gives the order seen in the logs. outsck / dexlayck / refck 0, tyck = the 3 old notes.
Not run on the phone yet. To watch: BUFFER_LOST lines with 17 at once, lens switches in quick succession, first DCG photo after the 50 MP <-> DCG button.
