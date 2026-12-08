# X200 Ultra probe v8: does only the first 50 MP session work?

There are two APKs. Run each once, and force-stop or reboot between them. Each takes about 2 minutes; keep the phone
still with the screen on.

- **`X200PROBE8A_UNSIGNED.apk`** (`com.xenius.camprobe8a`) → send `Download/x200probe8a.txt`
- **`X200PROBE8B_UNSIGNED.apk`** (`com.xenius.camprobe8b`) → send `Download/x200probe8b.txt`

No .raw files are needed.

## Why

v7 ruled out key 33: setting it to 2 before every test didn't help. What stays consistent:

- In every run, only the first 50 MP session completed a 12-frame burst. v5 T1 and v7 T1 (main) both got 12/12.
- Every later session stalled after 3–5 frames, the main too.
- After the first session the camera disappeared from the camera list for 12 s.

That suggests vivo's HAL handles the first full-size session after the app starts, but not a reopened one. For a
GCam port the key question is a different one: does a **second burst in the same session** work? GCam keeps one
session open and fires a burst per photo.

## Tests (12-frame bursts, viewfinder on, key 33 = 2, frames closed on arrival)

| Build | T1 | T2 | T3 |
|---|---|---|---|
| A | main: 3 bursts in one session, 2 s apart | tele: 3 bursts in one session | main: 1 burst |
| B | tele: 3 bursts in one session | main: 3 bursts in one session | tele: 1 burst |

## Reading the result

- If the first test's bursts all get 12/12 in both builds, including the tele in B, the first session works for any
  lens. A port must then keep one session open and never reopen the camera.
- If only burst 1 of the first session works, the HAL needs something between bursts.
- If the tele fails even as the first test, it has a lens-specific limit.
