# X96_378 — motion profile: ZSL frames 1–5 in the profile → ZSL shutter max 1/100 s

Exact parent: X96_375. Only `classes5.dex` changes: `balET254`, `balISO254`, `X96V.pv` + the startup marker text.

## Why
Owner 2026-12-15: a profile for motion — load it, and ZSL uses a faster shutter and fewer frames.

## How it works
- **Trigger** = the profile's own LMC setting **ZSL frames** (`pref_zsl_frames_key` of the current lens). 1–5 →
  motion mode. The frame count itself already comes from that setting (50 MP ZSL requests it + 2; 12 MP GCam merges it).
  Normal profiles must keep ZSL frames ≥ 6 (LMC's 0 / default = 7).
- **50 MP ZSL** (GR1 / GR3 / ER / SR; `balET254` / `balISO254` mode 0, called by `fire150` and `zsl186`): if the
  exposure would be longer than 10 ms → **ET 10 ms**, ISO = ET × ISO / 10 ms, capped at **3200 main / UW, 1600 tele /
  TC** (2× the normal caps). Above the cap the frame is darker; GCam brightens it. Shutter ≤ 10 ms: unchanged, and
  254's longer-shutter trade (`zslslow254`, 368) is skipped. Log per frame:
  `X96_378 MOTION 50MP ZSL ET=… ISO=… -> ET=10000000 ISO=…`.
- **DCG 12 MP ZSL** (not HDR+e: `acquire.he()`): GCam's fresh ZSL frames (2, at night 6) — `X96V.pv` still path, right
  after the plan ISO is read: ET > 10 ms → **ET 10 ms**, plan ISO × ET / 10 ms; then the usual 335 / 336 / 374 rules
  (DCG top 3200, beyond that darker). Log: `X96_378 MOTION DCG id=… GCam ET … -> 10000000, plan ISO -> …`.
  Limit: the viewfinder frames GCam keeps for ZSL are exposed by the driver and stay as they are.
- HDR+e is never changed. Off: `x96_motion378_off.txt`.

## Checks
`python3 build378.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_378_UNSIGNED.apk`; every other method equal after string
remapping; classes2 = X96_375's; APK CRC, byte equality, alignment PASS; tyck / outsck / dexlayck / refck 0 (247);
disassembly read (re-entry of the same DCG request: ET already 10 ms → no change).
- classes5 SHA256 `0c9327d45e8d28bdd3750eb91acbfb42f4b874ee44db5d1c736f2f62521341cb`
- APK SHA256 `4c3021b3fd98127aa18c1e8c2e0c745a4ff9dda5dce55e9519ed218b1c0b6ce3` (unsigned)

## Device result (owner, 16 Dec, log 414b6a40)
- `X96_378 MOTION` lines on 50 MP ZSL shots, EXIF 1/100 s. The owner now runs X96_378.
- Motion-profile photos were 3.2–3.4 MB against 21 MB in the main profile: GCam's report in the JPEG
  (`tools/gcam_shotlog`) showed `Gcam version: 1.0.695519190`, the APK's stock library, instead of J0qZ. Not this build:
  LMC loads the library at app start from `pref_custom_lib_selection_key` + profile tag (`_p2`…`_p6`) + lens suffix and
  falls back to the stock `gcastartup` when that value is not a `.so`. Fix: pick the library again inside the copied
  profile, restart. Settled (owner). Details: [handoff](../../docs/X96_378_HANDOFF.md#34-the-motion-profiles-3-mb-photos--an-lmc-profile-bug-not-ours).
