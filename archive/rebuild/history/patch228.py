#!/usr/bin/env python3
"""X96_228 = X96_227 vf_gen.py + dark viewfinder: one-shot centre AF sweep instead of continuous-video hunting.
Owner 18:13 'still not perfect' (log 82f03941, 227, tele in the dark, no taps): continuous-VIDEO AF in dark mode
hunted 2-15 s every time (PASSIVE_SCAN 764.9 -> 780.5 s), and the 10 s hold expiry restarted the hunt again and again.
GCam's tap (AF AUTO + one AF_TRIGGER START capture) locked in 1.15-1.45 s in the same light (log 2ff223ea).

Dark mode (X96_136) now does what a tap does, on the centre 30 % region:
- dark on / refocus -> m 3 sweep: one capture with AF_MODE AUTO + AF_TRIGGER START through GCam's own capture
  wrapper (Lpmw.f, same session / callback / handler as the repeating request), then the repeating request goes back
  to trigger IDLE (tg228). m 3 ends on FOCUSED_LOCKED / NOT_FOCUSED_LOCKED (after an ACTIVE_SCAN was seen, or 800 ms
  after the trigger) or after 3 s -> m 2 hold (lens stays, AE lock 4 s as before).
- dark on right after a locked tap (AF_STATE 4): the tap focus is kept (hold), no sweep, no timed refocus.
- refocus only when needed: focused hold lasts 30 s (was 10 s with a rescan hunt every time), not-focused 10 s, and
  sooner when the brightness (exposure x ISO, AE unlocked) changes more than 2x (scene change).
x96_sweep228_off.txt = 227 behaviour (continuous-video, 10 s hold)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'vf_gen.py'); src = p.read_text()
if 'X96_228' in src: sys.exit('already patched for 228')
assert hashlib.sha256(src.encode()).hexdigest().startswith('83e3d4206f2e'), 'expected the exact 227 vf_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:120])
    src = src.replace(old, new)

# fields, refs, constants
rep("          ('rh', OBJ), ('qw', OBJ), ('qp', OBJ)]",
    "          ('rh', OBJ), ('qw', OBJ), ('qp', OBJ), ('sw', 'I'), ('fs', 'I'), ('sc', 'I'), ('sr', 'I'), ('tg', 'J'), ('ei', 'J')]   # X96_228")
rep("    pmwh = g.M(PMW, 'h', '(' + PRJ + PLL + HND + ')I')\n",
    "    pmwh = g.M(PMW, 'h', '(' + PRJ + PLL + HND + ')I')\n    pmwf = g.M(PMW, 'f', '(' + PRJ + PLL + HND + ')I')   # X96_228: GCam's capture() wrapper\n")
rep("    msm = g.M(V, 'sm', '()V')\n", "    msm = g.M(V, 'sm', '()V'); mtg = g.M(V, 'tg228', '()V')   # X96_228\n")
rep("STN = 8\n", "STN = 8\nSWMS, SWMIN, HOLD2MS = 3000, 800, 30000   # X96_228 sweep timeout, min wait without a seen scan, focused hold\n")

# rz: sweep switch (marker), state reset
rep("    a.cs(0,S('x96_af_full_log.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[0]); a.mr(0); ip(a,0,5,'dbg154')\n",
    "    a.cs(0,S('x96_af_full_log.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[0]); a.mr(0); ip(a,0,5,'dbg154')\n"
    "    a.cs(0, S('x96_sweep228_off.txt')); a.inv(0x71, g.M(ME, 'flag154', '(' + STR + ')Z'), [0]); a.mr(0); a.raw(0xdf | 0 << 8, 0 | 1 << 8); ip(a, 0, 5, 'sw')   # X96_228\n"
    "    a.c4(0, 0); ip(a, 0, 5, 'fs'); ip(a, 0, 5, 'sc'); ip(a, 0, 5, 'sr'); a.raw(0x16 | 1 << 8, 0); ipw(a, 1, 5, 'ei')\n")

# ov: AF mode — m 1 continuous-VIDEO, m 2 hold / m 3 sweep AUTO
rep("    ig(a, 0, 13, 'm'); a.c4(4, 2); a.c4(6, 3); a.b22(0x33, 0, 4, 'saf'); a.c4(6, 1)   # m 2 -> AUTO (hold), else VIDEO\n",
    "    ig(a, 0, 13, 'm'); a.c4(4, 1); a.c4(6, 1); a.b22(0x33, 0, 4, 'saf'); a.c4(6, 3)   # m 1 -> VIDEO, m 2 hold / m 3 sweep -> AUTO (X96_228)\n")

# tg228(): one AF trigger capture through GCam's capture wrapper, then the repeating request (trigger IDLE)
rep("    # ---- vf(Object request, Object result): v5 this, v6 CaptureRequest, v7 TotalCaptureResult (every frame) ----\n",
    "    # ---- X96_228 tg228(): v9 this. Centre AF sweep: one capture AF AUTO + AF_TRIGGER START (like GCam's tap), then ri ----\n"
    "    a = A(); a.L('t0')\n"
    "    igo(a, 0, 9, 'rl'); a.b21(0x38, 0, 'ret'); igo(a, 1, 9, 'rw'); a.b21(0x38, 1, 'ret'); igo(a, 2, 9, 'rc'); a.b21(0x38, 2, 'ret')\n"
    "    igo(a, 3, 9, 'rh'); igo(a, 4, 9, 'ro'); a.b21(0x38, 4, 'ret')\n"
    "    a.t21(0x1f, 0, tPIC); a.raw(0x54 | 5 << 8 | 0 << 12, fPa); a.t21(0x1f, 5, tBLD)\n"
    "    a.inv(0x6e, mrs, [9, 5, 4]); a.inv(0x6e, mov, [9, 5, 4])\n"
    "    a.c4(6, 1); a.inv(0x71, ivo, [6]); a.mro(6); sget(a, 7, qAFT); a.inv(0x6e, bset, [5, 7, 6])\n"
    "    a.inv(0x6e, picp, [0]); a.mro(6)\n"
    "    a.t21(0x1f, 1, tPMW); a.t21(0x1f, 2, tPLL); a.t21(0x1f, 3, tHND)\n"
    "    a.inv(0x6e, pmwf, [1, 6, 2, 3])\n"
    "    a.c4(6, 0); a.inv(0x71, ivo, [6]); a.mro(6); a.inv(0x6e, bset, [5, 7, 6])\n"
    "    a.cs(8, S('X96_228 centre AF sweep: one-shot AF trigger sent')); a.inv(0x71, lg, [8])\n"
    "    a.inv(0x6e, mri_, [9])\n"
    "    a.L('t1')\n"
    "    a.L('ret'); a.raw(0x000e)\n"
    "    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 1, 'X96_228 sweep failed: ')\n"
    "    a.inv(0x6e, sbo, [2, 0]); a.inv(0x6e, sbt, [2]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x000e)\n"
    "    c_tg = (10, 1, 5, a.done(), tries(a))\n\n"
    "    # ---- vf(Object request, Object result): v5 this, v6 CaptureRequest, v7 TotalCaptureResult (every frame) ----\n")
rep("('sm', '()V', 0x1, c_sm)],", "('sm', '()V', 0x1, c_sm), ('tg228', '()V', 0x1, c_tg)],")

# sm: dark on right after a locked tap -> keep the tap focus (hold)
rep("    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); a.c4(11, 1); a.cs(12, S('dark on: continuous-video AF, centre AF / AE regions')); a.go('gx')\n",
    "    ig(a, 13, 15, 'sw'); a.b21(0x38, 13, 'dk2'); a.c4(13, 4); a.b22(0x33, 1, 13, 'dk2')   # X96_228\n"
    "    a.c4(14, 6); a.cs(12, S('dark on: tap focus kept (AF hold)')); a.go('hent')\n"
    "    a.L('dk2')\n"
    "    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); a.c4(11, 1); a.cs(12, S('dark on: centre AF / AE regions')); a.go('gx')\n")
# sm: m 3 sweep state
rep("    a.L('m2')\n    a.c4(13, 2); a.b22(0x33, 10, 13, 'sm2')\n",
    "    a.L('m2')\n"
    "    a.c4(13, 3); a.b22(0x33, 10, 13, 'm2b')   # X96_228 m 3: centre AF sweep running\n"
    "    a.b22(0x33, 1, 13, 's3a'); a.c4(14, 1); ip(a, 14, 15, 'sc')\n"
    "    a.L('s3a'); a.c4(13, 4); a.b22(0x32, 1, 13, 's3d'); a.c4(13, 5); a.b22(0x33, 1, 13, 's3t')\n"
    "    a.L('s3d'); ig(a, 14, 15, 'sc'); a.b21(0x39, 14, 's3ok')\n"
    "    elapsed('tg'); cw(18, SWMIN); cmpw(16, 18); a.b21(0x3c, 13, 's3ok'); a.go('sm2')\n"
    "    a.L('s3t'); elapsed('tg'); cw(18, SWMS); cmpw(16, 18); a.b21(0x3d, 13, 'sm2')\n"
    "    a.c4(14, 5); a.cs(12, S('centre AF sweep timeout -> hold')); a.go('hent')\n"
    "    a.L('s3ok'); a.raw(0x01 | 14 << 8 | 1 << 12); a.cs(12, S('centre AF sweep done -> hold')); a.go('hent')\n"
    "    a.L('m2b')\n"
    "    a.c4(13, 2); a.b22(0x33, 10, 13, 'sm2')\n")
# sm: hold — brightness change refocus, hold length by sweep result
rep("    a.L('nael')\n    elapsed('th'); cw(18, HOLDMS); cmpw(16, 18); a.b21(0x3d, 13, 'sm2')\n"
    "    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); ip(a, 14, 15, 'ae'); a.c4(11, 1); a.cs(12, S('hold expired -> continuous-video AF'))\n"
    "    a.L('sm2')\n",
    "    a.L('nael')\n"
    "    ig(a, 14, 15, 'ae'); a.b21(0x39, 14, 'nei')   # X96_228: AE unlocked, exposure x ISO changed > 2x vs hold start -> refocus\n"
    "    cw(18, 1000); a.raw(0x9e | 16 << 8, 4 | 18 << 8); a.raw(0x81 | 13 << 8 | 6 << 12); a.raw(0x9d | 16 << 8, 16 | 13 << 8)\n"
    "    igw(a, 13, 15, 'ei'); cw(18, 0); a.raw(0x31 | 0 << 8, 13 | 18 << 8); a.b21(0x38, 0, 'nei')\n"
    "    a.raw(0x9b | 18 << 8, 13 | 13 << 8); a.raw(0x31 | 0 << 8, 16 | 18 << 8); a.b21(0x3c, 0, 'eic')\n"
    "    a.raw(0x9b | 18 << 8, 16 | 16 << 8); a.raw(0x31 | 0 << 8, 18 | 13 << 8); a.b21(0x3b, 0, 'nei')\n"
    "    a.L('eic'); a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); a.c4(11, 1); a.cs(12, S('brightness changed > 2x -> refocus')); a.go('sm2')\n"
    "    a.L('nei')\n"
    "    elapsed('th'); ig(a, 14, 15, 'sr'); a.c4(13, 6); a.b22(0x32, 14, 13, 'sm2')   # tap focus kept: no timed refocus\n"
    "    a.c4(13, 4); a.b22(0x33, 14, 13, 'hx1'); cw(18, HOLD2MS); a.go('hx2')\n"
    "    a.L('hx1'); cw(18, HOLDMS)\n"
    "    a.L('hx2'); cmpw(16, 18); a.b21(0x3d, 13, 'sm2')\n"
    "    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); ip(a, 14, 15, 'ae'); a.c4(11, 1); a.cs(12, S('hold expired -> refocus'))\n"
    "    a.go('sm2')\n"
    "    # X96_228 hold entry: v14 = sweep result (4 focused, 5 not focused, 6 tap kept), v12 message\n"
    "    a.L('hent'); ip(a, 14, 15, 'sr'); a.c4(10, 2); a.c4(11, 1); ipw(a, 8, 15, 'th'); ipw(a, 8, 15, 'ta'); a.c4(14, 1); ip(a, 14, 15, 'ae')\n"
    "    cw(18, 1000); a.raw(0x9e | 16 << 8, 4 | 18 << 8); a.raw(0x81 | 13 << 8 | 6 << 12); a.raw(0x9d | 16 << 8, 16 | 13 << 8)\n"
    "    a.raw(0x05 | 13 << 8, 16); ipw(a, 13, 15, 'ei')\n"
    "    a.L('sm2')\n"
    "    # X96_228: m 1 with the sweep on -> m 3, fire the one-shot trigger at the end (tg228)\n"
    "    ig(a, 13, 15, 'sw'); a.b21(0x38, 13, 'sm2b'); a.c4(13, 1); a.b22(0x33, 10, 13, 'sm2b')\n"
    "    a.c4(10, 3); a.c4(14, 1); ip(a, 14, 15, 'fs'); ipw(a, 8, 15, 'tg'); a.c4(14, 0); ip(a, 14, 15, 'sc'); ip(a, 14, 15, 'st'); a.c4(11, 1)\n"
    "    a.L('sm2b')\n")
# self-heal: expected AF mode — m 1 VIDEO, m 2 / 3 AUTO
rep("        a.L('hou'); a.c4(14, 3); a.c4(13, 2); a.b22(0x33, 10, 13, 'hcx'); a.c4(14, 1)\n",
    "        a.L('hou'); a.c4(14, 1); a.c4(13, 1); a.b22(0x33, 10, 13, 'hcx'); a.c4(14, 3)   # X96_228: m 1 VIDEO, else AUTO\n")
# end of sm: fire the sweep (tg228) instead of a plain re-send
rep("        a.b21(0x38, 11, 'ret'); ipw(a, 8, 15, 'tr'); a.inv(0x6e, mri_, [15])    # tr here: a failing re-send is not retried every frame\n",
    "        a.b21(0x38, 11, 'ret'); ipw(a, 8, 15, 'tr')    # tr here: a failing re-send is not retried every frame\n"
    "        ig(a, 13, 15, 'fs'); a.b21(0x38, 13, 'nfs'); a.c4(13, 0); ip(a, 13, 15, 'fs'); a.inv(0x6e, mtg, [15]); a.go('ret')   # X96_228\n"
    "        a.L('nfs'); a.inv(0x6e, mri_, [15])\n")
p.write_text(src)
print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
