# X96 389 paired preview test
Use main ID3 at 50 MP. No markers reproduces the 388 default. Force-stop between runs. Place x96_pair389_on.txt in Download to add only vivo.control.echo.mode=2 and vivo.control.ultra_highresolution=0 on session and repeating builders. The file is a presence marker. Check x96.txt for X96_389 ID3 PAIR. Keep the subject, orientation, light and XML fixed. Remove the file and restart for baseline. A difference tests the combination only. RawR and 388 cannot read this switch.

Do not combine with other markers. Precedence is x96_probe389_off.txt (385 session settings), paired marker, x96_keys389_on.txt (all four), default. 388 markers ignored. Native reader, still burst, missing-frame handling and AF logic inherited from 388. Android behavior needs on-device confirmation.

Rebuild from the same parent as 388 with Python 3.12

    python3 -I rebuild/X96_389/build389.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_389_UNSIGNED.apk
    python3 -I rebuild/X96_389/verify389.py XENIUS_X96_385_UNSIGNED.apk XENIUS_X96_389_UNSIGNED.apk
