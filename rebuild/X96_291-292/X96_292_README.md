# X96_292 — ART register allocation hotfix

Build on exact X96_290 unsigned APK (SHA256 3d888ae996094ff01b1e7764e6657fcce394aa4cdd89a677c6ac45105ed3b560). Run `python3 build291.py XENIUS_X96_290_UNSIGNED.apk XENIUS_X96_292_UNSIGNED.apk`, then `python3 test291.py` in this directory. The builder name and log labels remain 291 intentionally. Requires clang, ld.lld and host C compiler.

X96_291 failed ART verification at acquire.hp278(Object) code unit 0x104: v1 conflict. At 0xf8 the new const-wide/16 v0,3000 overwrote v1 (properties map). Use v2:v3 instead, cmp-long v0,v13,v2 and if-ltz v0. Four instruction words changed at f8/fa/fb/fc. All other code in classes5.dex is unchanged relative to 291 (except DEX checksum/signature). All 2562 other APK entries byte-identical to 291. Output SHA256 066512167adfae2c554e86ddc48025e14c8598698e13c7401518d5b9edb48fa4.

Host native sampler checks and emitted instruction simulation (1152 AE cases, hysteresis sequence) pass. DEX relocation/branch checks and APK CRC pass. No Android ART runtime available here; phone verification required. Feature remains opt-in: Experimental > Bright-area EV or x96_bright291_on.txt. First confirm launch with switch off, then enable and test sky-heavy scenes. Expected logs X96_291 bright-area share x1e5=, held x1e5= and bright-area EV x1000=. Preserve X96_290 fallback.
