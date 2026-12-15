# X96_370 — fix: crash from the "Captured" toast

Exact parent: **X96_369** (`220466f7…8272`, classes5 `2cab020d…447f`). Only `acquire.run` changes (+ startup marker).
No switch: it is a crash fix.

Owner's crash report, 15 Dec 13:28 (`LMC9.6_VIVO_V2562…Prop`): `NullPointerException: Can't toast on a thread that has
not called Looper.prepare()` in `acquire.run` (pc 35 = X96_365's "Captured - you can move the phone" toast), called
from LMC's `MC.c2a.getC2apiPref` on a camera thread while the camera was closing.

Why: when a shot's last 50 MP frame arrives, `next150` stores the toast text (`X96TOAST365`) and posts a fresh
`acquire` to the main thread to show it. But LMC's `getC2apiPref` also runs `new acquire().run()` on whatever thread
builds a camera request. If that came first — here a request built while the camera closed (shutter pressed again /
mode or lens change / leaving the app right as a shot finished) — it took the text and made the Toast off the main
thread: app crash. The photo itself was already saved.

Fix: `run()` pc 16 takes the toast text only on the main thread (`Looper.myLooper() == Looper.getMainLooper()`);
on any other thread it goes on as when no toast is pending (pc 43), and the posted main-thread run shows it.

Checks: tyck / outsck / dexlayck / refck 0 problems (247 methods); test369.py (40 checks) passes on 370; only `run`
differs from 369.
- classes5 SHA256 `cf70e7bc37ded40ca5b774125ebc57001313bb0a7871e26f8ff461b260687d44`
- APK SHA256 `6c6d8c0d760a3f802ab0903be841514de6f4106075547fb6f8cb29fde7f2731f`
