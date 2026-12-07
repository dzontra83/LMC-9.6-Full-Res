#!/usr/bin/env python3
"""X96_254 helper part: GR1 ZSL on the main camera gets a longer shutter at the same brightness (less noise).
Owner 09:29 / 09:34 ("Do A"): GR1 ZSL in daylight was 2-5x grainier than Ray (flat-area luma noise 2.1-3.1 vs 0.3-1.2).
GR1 ZSL ran at GCam's plan, 1/125 s ISO 144 (09:08) or 1/87 s ISO 296 (08:41); Ray used 1/64-1/23 s at ISO 50, i.e.
2-4x more light per frame for about the same ET x ISO.
balET254 / balISO254 (J et, I iso, I mode) wrap balET212 / balISO212 (209 inside) at the two ZSL sites (174 viewfinder
policy, 186 plan); HDR+E keeps balX212. After bal212, for ZSL (mode 0) on the main camera (X96ID '3') in GR1
(quick_save 3), no manual shutter (X96MANUALNS), no Download/x96_zslslow254_off.txt, ISO above 50:
  newET = min(33.3 ms, ET x ISO / 50); if newET > ET: ET = newET, ISO = ET x ISO / newET (>= 50).
ET x ISO is unchanged, so brightness and clipping stay the same; frames already at 33 ms or longer (dim light, night)
are unchanged. Log: X96_254 GR1 ZSL longer shutter ET=... ISO=... -> ET=... ISO=...
Trade-off: moving subjects (people, cars, branches) blur more within a frame; the burst takes longer to capture."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_254' in src: sys.exit('already patched for 254')
assert hashlib.sha256(src.encode()).hexdigest().startswith('a942cbc2d866'), 'expected the exact X96_253 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
CODE = r"""
    # X96_254: GR1 main ZSL: longer shutter (<= 33.3 ms), lower ISO (>= 50), same ET*ISO. (J et v12:v13, I iso v14, I mode v15)
    def bal254(want_et):
        b212 = g.M(ME, 'balET212', '(JII)J'); i212 = g.M(ME, 'balISO212', '(JII)I')
        a=A(); a.L('t0')
        a.inv(0x71,b212,[12,13,14,15]); a.mrw(0); a.inv(0x71,i212,[12,13,14,15]); a.mr(2)   # v0:v1 et1, v2 iso1
        a.b21(0x39,15,'keep')                                                                  # HDR+E: as 212
        a.inv(0x71,getp,[]); a.mro(3); a.cs(4,S('X96ID')); a.inv(0x72,mget,[3,4]); a.mro(4)
        a.cs(5,S('3')); a.inv(0x6e,oeq,[5,4]); a.mr(5); a.b21(0x38,5,'keep')                  # main camera only
        a.cs(4,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[4]); a.mr(4); a.c4(5,3); a.b22(0x33,4,5,'keep')   # GR1
        a.cs(4,S('X96MANUALNS')); a.inv(0x72,mget,[3,4]); a.mro(4); a.b21(0x39,4,'keep')      # manual shutter
        a.cs(4,S('x96_zslslow254_off.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'keep')
        a.c16(4,50); a.b22(0x37,2,4,'keep')                                                    # ISO <= 50
        a.raw(0x81|6<<8|2<<12); a.raw(0xbd|6<<8|0<<12)                                         # v6:v7 = P = iso1 * et1
        a.raw(0x81|10<<8|4<<12); a.raw(0x04|8<<8|6<<12); a.raw(0xbe|8<<8|10<<12)               # v8:v9 = P / 50
        a.raw(0x17|10<<8,33333333&65535,33333333>>16); a.raw(0x31|4<<8,8|10<<8); a.b21(0x3d,4,'capok'); a.raw(0x04|8<<8|10<<12); a.L('capok')
        a.raw(0x31|4<<8,8|0<<8); a.b21(0x3d,4,'keep')                                          # not longer than et1
        a.raw(0x04|10<<8|6<<12); a.raw(0xbe|10<<8|8<<12); a.raw(0x84|5<<8|10<<12)              # v5 = (int)(P / newET)
        if want_et:
            a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,4,'X96_254 GR1 ZSL longer shutter ET='); a.inv(0x6e,sbj,[3,0,1]); app(a,3,4,' ISO='); a.inv(0x6e,sbI,[3,2])
            app(a,3,4,' -> ET='); a.inv(0x6e,sbj,[3,8,9]); app(a,3,4,' ISO='); a.inv(0x6e,sbI,[3,5]); app(a,3,4,' (same ET*ISO)'); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3])
            a.raw(0x10|8<<8)
        else:
            a.raw(0x0f|5<<8)
        a.L('keep')
        a.raw(0x10|0<<8) if want_et else a.raw(0x0f|2<<8)
        a.L('t1')
        a.L('h'); a.raw(0x0d)
        if want_et: a.inv(0x71,b212,[12,13,14,15]); a.mrw(0); a.raw(0x10|0<<8)
        else: a.inv(0x71,i212,[12,13,14,15]); a.mr(0); a.raw(0x0f|0<<8)
        w=a.done(); return (16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_balET254=bal254(True); code_balISO254=bal254(False)
"""
rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + CODE)
rep("('balISO212','(JII)I',0x9,code_balISO212), ",
    "('balISO212','(JII)I',0x9,code_balISO212), ('balET254','(JII)J',0x9,code_balET254), ('balISO254','(JII)I',0x9,code_balISO254), ")
# ZSL 174 viewfinder policy (mode 0)
rep("    a.c4(8, 0); a.inv(0x71, g.M(ME, 'balET212', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO212', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_212 (209 inside)\n",
    "    a.c4(8, 0); a.inv(0x71, g.M(ME, 'balET254', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO254', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_254 (212, 209 inside)\n")
# ZSL at GCam's plan (186)
rep("    a.inv(0x71,g.M(ME,'balISO212','(JII)I'),[8,9,10,12]); a.mr(13); a.inv(0x71,g.M(ME,'balET212','(JII)J'),[8,9,10,12]); a.mrw(8)   # X96_212\n",
    "    a.inv(0x71,g.M(ME,'balISO254','(JII)I'),[8,9,10,12]); a.mr(13); a.inv(0x71,g.M(ME,'balET254','(JII)J'),[8,9,10,12]); a.mrw(8)   # X96_254 (212 inside)\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
