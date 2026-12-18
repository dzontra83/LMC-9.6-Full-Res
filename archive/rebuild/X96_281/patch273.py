#!/usr/bin/env python3
"""X96_273 helper part. Owner 09:04 / 09:16 (crashes 08:52:55 and 09:01:47, log a64be1b5): after a 50 MP burst that
delivered nothing (08:52: the camera HAL hit a fatal error 0.27 s after the burst; 09:01: the HAL stopped delivering
any frame, viewfinder included), GCam got 12 MP stand-ins. Static metadata says 8192x6144, so GCam's native code read
the 4080x3064 RAW buffer as 50 MP and ran off its end (tombstone 22812: fault one page past dmabuf
FWK_EXT_32_4080x3064; both crashes at the same pc).
sb273(Lprw;)Lprw;: the stand-in becomes 50 MP. Once per shot a direct 8192x6144 RAW16 buffer is filled by N.u from
the 12 MP frame (each pixel -> 2x2 block = quad layout of the same CFA, centred at a multiple of 4, borders from the
same phase); every stand-in of the shot is an X96U over its own 12 MP frame (timestamp, metadata, close delegate)
reporting 8192x6144 with that buffer as its plane. Any failure (no memory, rc != 0) keeps the old behaviour.
Normal shots are untouched (only the 'no 50 MP frame in 3 s' path calls it)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_273' in src: sys.exit('already patched for 273')
assert hashlib.sha256(src.encode()).hexdigest().startswith('2ce83536d2a1'), 'expected the exact X96_272 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
# native N.u
rep("('t', '()I', 0x109, None)", "('t', '()I', 0x109, None), ('u', '(' + BB + 'III' + BB + ')I', 0x109, None)")
# X96U class next to X96K
rep("    g.cls(CCL, OBJ, 0x1, [('<init>', '(' + PRW + ')V', 0x10001, c_ci2)], virt, ['Lprw;'], [('i', PRW)])\n",
    "    g.cls(CCL, OBJ, 0x1, [('<init>', '(' + PRW + ')V', 0x10001, c_ci2)], virt, ['Lprw;'], [('i', PRW)])\n" + r'''
    # X96_273 X96U: Lprw 50 MP stand-in = a 12 MP frame (timestamp / metadata / close delegate) reported as 8192x6144
    #   (c() = width, b() = height) with the shot's 2x buffer as its single RAW16 plane (X96P, 16384-byte rows)
    UCL = 'LX96U;'; fUi = g.Fd(UCL, 'i', PRW); fUb = g.Fd(UCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fUi); a.raw(0x5b | 2 << 8 | 0 << 12, fUb); a.raw(0x000e)
    c_ui = (3, 3, 1, a.done())
    virt = []
    for nm, ret in (('a', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fUi); a.inv(0x72, g.M(PRW, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    for nm, v in (('b', 6144), ('c', 8192)):
        a = A(); a.c16(0, v); a.raw(0x0f); virt.append((nm, '()I', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 2 << 12, fUi); a.inv(0x72, g.M(PRW, 'd', '()J'), [0]); a.mrw(0); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (3, 1, 1, a.done())))
    a = A(); a.t21(0x22, 0, g.T(RECT)); a.c4(1, 0); a.c4(2, 0); a.c16(3, 8192); a.c16(4, 6144)
    a.inv(0x70, g.M(RECT, '<init>', '(IIII)V'), [0, 1, 2, 3, 4]); a.raw(0x11)
    virt.append(('e', '()' + RECT, 0x1, (6, 1, 5, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fUi); a.inv(0x72, g.M(PRW, 'j', '()Lpic;'), [0]); a.mro(0); a.raw(0x11)
    virt.append(('j', '()Lpic;', 0x1, (2, 1, 1, a.done())))
    a = A(); a.t21(0x22, 0, tP); a.raw(0x54 | 1 << 8 | 2 << 12, fUb); a.inv(0x70, pinit, [0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [0]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (3, 1, 2, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fUi); a.inv(0x6e, g.M(OBJ, 'toString', '()' + STR), [0]); a.mro(0); a.raw(0x11)
    virt.append(('toString', '()' + STR, 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fUi); a.inv(0x72, g.M(PRW, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fUi); a.inv(0x72, g.M(PRW, 'close', '()V'), [0]); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    g.cls(UCL, OBJ, 0x1, [('<init>', '(' + PRW + BB + ')V', 0x10001, c_ui)], virt, ['Lprw;'], [('i', PRW), ('b', BB)])
''')
# per-shot reset of the shared stand-in buffer
rep("    for k in ('X96BL272',", "    for k in ('X96SB273','X96BL272',")
# sb273
CODE = r'''
    # X96_273: sb273(Lprw;)Lprw; - see patch273.py (p0 = v9)
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96SB273')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'have')
    a.inv(0x72,g.M(PRW,'g','()'+LST),[9]); a.mro(3); a.c4(4,0); a.inv(0x72,g.M(LST,'get','(I)'+OBJ),[3,4]); a.mro(3); a.t21(0x1f,3,tPLV)
    a.inv(0x72,prvb,[3]); a.mro(4); a.inv(0x72,prvr,[3]); a.mr(5)
    a.inv(0x72,g.M(PRW,'c','()I'),[9]); a.mr(6); a.inv(0x72,g.M(PRW,'b','()I'),[9]); a.mr(7)
    a.c32(8,8192*6144*2); a.inv(0x71,g.M(BB,'allocateDirect','(I)'+BB),[8]); a.mro(2)
    a.inv(0x71,g.M(NCL,'u','('+BB+'III'+BB+')I'),[4,5,6,7,2]); a.mr(8); a.b21(0x39,8,'bad')
    a.inv(0x72,mput,[0,1,2])
    a.cs(1,S('X96_273 50 MP stand-in built from the 12 MP frame (2x, quad layout) instead of handing GCam 12 MP')); a.inv(0x71,lg,[1])
    a.L('have'); a.t21(0x1f,2,tBB)
    a.t21(0x22,3,g.T('LX96U;')); a.inv(0x70,g.M('LX96U;','<init>','('+PRW+BB+')V'),[3,9,2])
    a.L('t1'); a.raw(0x11|3<<8)
    a.L('bad'); a.cs(1,S('X96_273 stand-in not built (native rc != 0), 12 MP frame kept')); a.inv(0x71,lg,[1]); a.raw(0x11|9<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_273 stand-in failed, 12 MP frame kept: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x11|9<<8)
    w=a.done(); code_sb273=(10,1,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('retry272','()V',0x9,code_retry272),", "('retry272','()V',0x9,code_retry272), ('sb273','('+PRW+')'+PRW,0x9,code_sb273),")
# the 'no 50 MP frame' fallback returns the stand-in
rep("    a.cs(0, S('no 50 MP frame in 3 s')); a.c4(1, 0); a.inv(0x71, g.M(ME,'dump258','('+STR+'Z)V'), [0, 1])   # X96_258\n    a.raw(0x11 | 14 << 8)\n",
    "    a.cs(0, S('no 50 MP frame in 3 s')); a.c4(1, 0); a.inv(0x71, g.M(ME,'dump258','('+STR+'Z)V'), [0, 1])   # X96_258\n"
    "    a.inv(0x71, g.M(ME,'sb273','('+PRW+')'+PRW), [14]); a.mro(14)   # X96_273: 50 MP stand-in\n    a.raw(0x11 | 14 << 8)\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
