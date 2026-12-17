# X96_386 • X300 Ultra main AF comparison

Unsigned experimental update for the same package as 385. Keep the signed 385 APK available. No changes to native processing, resources, manifest or signing. Test only the viewfinder. Main custom 50 MP capture is deliberately unavailable in either comparison arm. The UI may still show 50 MP. No claims about stills or stock-camera equivalence.

## Why

During the 385 test, the owner held on a distant subject. Seconds 5 to 25 had 333 results at ISO 4551 and 60 ms. Four passive scans occurred without any new trigger. The longest had 16 moving-lens results with the same reported distance. Mode 4 with AUTO antibanding was active. Focus distance alone cannot show whether the scene was sharp.

## Compare

1. Sign normally. Use main, the same XML, resolution toggle, orientation and zoom as the last test. Remove any old x96_stockaf385_off.txt, x96_probe386_off.txt and x96_id3_386.txt markers from Download before starting. No marker is required for ID2.
2. Point at the same detailed distant subject under difficult lighting and hold steady for 25 seconds. Move to a close object for 5 seconds and back to the distant subject for 5 seconds. No taps, zoom changes, shutter or rotation. Stop and preserve Download/x96.txt as 386_first.txt.
3. Create empty Download/x96_id3_386.txt. Force-stop and reopen. Repeat and save the new log as 386_control.txt. Note when the preview visibly blurred in each run. If ID2 fails to start, preserve that log and use the control switch. No clearing of app data is required.
4. To disable the experiment, create empty Download/x96_probe386_off.txt and force-stop and reopen. This takes precedence over the ID3 control. For normal photography use the saved 385 build. No persistent settings are edited by the probe.

## Interpretation

The first open log X96_090 names the requested GCam slot. X96_386 checking main reports the logical camera's own characteristics. The app requests ID2 only after finding exact 4080×3064 RAW_SENSOR in the ordinary map. An unavailable map or incompatible size selects the ID3 control before opening. The capability check cannot guarantee open or stream configuration. An open/session error does not automatically retry.

Use X96_386 onConfigured device= and device386 on AF_FRAME to distinguish the actual device from the slot. active386 is the active physical ID reported by Camera2, potentially null. Compare focal386, zoom386 and crop386. Only compare matched views. If both runs used ID3 there is no logical test. A switch to another physical lens confounds the comparison.

## Changes from 385

- classes2.dex passes the routed string to both CameraManager.openCamera and the expected ID in its callback. The handler and executor routes both consume the existing acquire.apply result. The executor path constructs its callback after the decision. Its manager try range still begins after construction. All callback ID checks remain.
- classes5.dex retains ID3 as the main settings slot. Logical ID2 is a device selection at open time. GCam's pre-open profile and characteristics cache remain those for the selected main slot. Session and preview use the existing 385 AF policy. The diagnostic omits the extra 8192×6144 reader and bypasses fire150 on main. The original preview output list is returned. The stock Vivo camera uses a different stream combination.
- Both switches are read through flag154 and cached until process restart. The opt-out restores the original main camera and full-resolution path. Extra logging remains.

## Reproduce

Run from the extracted root with Python 3.12 and the exact unsigned 385 parent. No APK or signing key is in the ZIP. Choose fresh output paths.

    python3 -I rebuild/X96_386/build386.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_386_UNSIGNED.apk --listing methods.txt
    python3 -I rebuild/X96_386/verify386.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_386_UNSIGNED.apk

The checks cover ZIP payloads, CRC, alignment, DEX layout, outgoing arguments, register and reference flows on edited code, and 14 host tests. These checks cannot validate Android installation, vendor routing or lens behavior. The included test384.py supplies interpreter support. Run test386.py via the verifier.

## SHA-256

    479526316bca16bbf8858b21609af6eec1befb23a9dc3253804392c2301c42e0  XENIUS_X96_385_UNSIGNED.apk
    5652e4aece485f80d05435ea1ebfc4fa1c27377a26b4552879b7c6116a78fba0  XENIUS_X96_386_UNSIGNED.apk
    cfa2d0a4545fc9e959610a4d635a37c658b178b559dab68040463c1d58b8e348  out386/classes2.dex
    a7c980731699ee636c8849ff8a3f842ccc098b0a24a3fe793a63f96e958a639a  out386/classes5.dex
