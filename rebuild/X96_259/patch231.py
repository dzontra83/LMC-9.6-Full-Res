#!/usr/bin/env python3
"""X96_231 = X96_230 + tele (camera 5) ZSL EV offset by scene light (helper_gen.py; vf_gen.py unchanged).
Owner 23:29 / 23:41 (tele GR1 pair EV 0 / -0.33 at night): '-0.3 in lit night scenes, maybe, -0.2 in indoor light,
and -0.1 in daylight' (no light: unchanged, as on the main camera).
Same site and mechanism as X96_230 (GCam's slider value at AeShotParams.g(F); 50 MP mode, ZSL only). The tele lets in
less light than the main camera, so its bands sit higher, from the tele meters in the logs (T = ET ns x ISO):
  T <= 2e9 (daylight / overcast)             -0.1
  2e9 .. 1e10                                ramp -0.1 -> -0.2
  1e10 .. 2.5e10 (indoor; lamp-lit plant 2.3e10) -0.2
  2.5e10 .. 4e10                             ramp -0.2 -> -0.3
  4e10 .. 2.5e11 (lit night; streets 3.9e10 .. 1.6e11, 23:25 7.5e10) -0.3
  2.5e11 .. 7e11                             ramp -0.3 -> 0
  >= 7e11 (no light; dark room 1.0e12)       0 (unchanged)
Both curves now come from one generator (piecewise linear in log10 T); ev230 keeps 230's main-camera points.
UW, teleconverter (9), front, HDR+e unchanged. Off: x96_teleev231_off.txt (tele only)."""
import hashlib, math, re, struct, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_231' in src: sys.exit('already patched for 231')
assert hashlib.sha256(src.encode()).hexdigest().startswith('2425177d4550'), 'expected the exact X96_230 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:120])
    src = src.replace(old, new)

def gen(name, pts):
    """Python source for a static (J)F method: piecewise linear in log10(T) through pts [(T, ev)], clamped."""
    def dw(r, v): u = struct.unpack('<4H', struct.pack('<d', v)); return "a.raw(0x18 | %d << 8, %d, %d, %d, %d)" % ((r,) + u)
    def ret(v):
        if v == 0: return "a.c4(4, 0); a.raw(0x0f | 4 << 8)"
        u = struct.unpack('<2H', struct.pack('<f', v)); return "a.raw(0x14 | 4 << 8, %d, %d); a.raw(0x0f | 4 << 8)" % u
    CMP = "a.raw(0x30 | 4 << 8, 0 | 2 << 8)"
    xs = [(math.log10(t), e) for t, e in pts]
    L = ["    a = A(); a.raw(0x86 | 0 << 8 | 6 << 12); a.inv(0x71, g.M('Ljava/lang/Math;', 'log10', '(D)D'), [0, 1]); a.mrw(0)"]
    L.append("    %s; %s; a.b21(0x3c, 4, '%s1'); %s" % (dw(2, xs[0][0]), CMP, name, ret(xs[0][1])))
    for i in range(1, len(xs)):
        (x0, y0), (x1, y1) = xs[i - 1], xs[i]
        nxt = "a.b21(0x3b, 4, '%s%d')" % (name, i + 1)
        if y1 == y0: body = ret(y0)
        else:
            k = (y1 - y0) / (x1 - x0); c = y0 - k * x0
            body = "%s; a.raw(0xad | 2 << 8, 2 | 0 << 8); %s; a.raw(0xab | 2 << 8, 2 | 4 << 8); a.raw(0x8c | 4 << 8 | 2 << 12); a.raw(0x0f | 4 << 8)" % (dw(2, k), dw(4, c))
        L.append("    a.L('%s%d'); %s; %s; %s; %s" % (name, i, dw(2, x1), CMP, nxt, body))
    L.append("    a.L('%s%d'); %s; code_%s = (8, 2, 2, a.done())" % (name, len(xs), ret(xs[-1][1]), name))
    return '\n'.join(L) + '\n'

MAIN = [(1e9, -0.2), (1e10, -0.7), (1.2e11, -0.7), (3.5e11, 0.0)]                                   # X96_230
TELE = [(2e9, -0.1), (1e10, -0.2), (2.5e10, -0.2), (4e10, -0.3), (2.5e11, -0.3), (7e11, 0.0)]       # X96_231
m = re.search(r"    # X96_230: ev230\(T\).*?code_ev230 = \(8, 2, 2, a\.done\(\)\)\n", src, re.S); assert m
src = src[:m.start()] + ("    # X96_230 / X96_231: ZSL EV offset curves from the viewfinder meter T = ET ns x ISO (piecewise linear in log10 T)\n"
                         + gen('ev230', MAIN) + gen('evt231', TELE)) + src[m.end():]
rep("('ev230','(J)F',0x9,code_ev230),", "('ev230','(J)F',0x9,code_ev230), ('evt231','(J)F',0x9,code_evt231),")
# site: main (3) -> ev230, tele (5) -> evt231; v10 = 0 main / 1 tele until the curve call
rep("    a.cs(6, S('3')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x38, 8, 'aer')\n"
    "    a.cs(6, S('x96_mainev230_off.txt')); a.inv(0x71, flag154, [6]); a.mr(8); a.b21(0x39, 8, 'aer')\n",
    "    a.cs(6, S('3')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x39, 8, 'mn231')   # X96_231: tele 5 too\n"
    "    a.cs(6, S('5')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x38, 8, 'aer')\n"
    "    a.cs(6, S('x96_teleev231_off.txt')); a.inv(0x71, flag154, [6]); a.mr(8); a.b21(0x39, 8, 'aer'); a.c4(10, 1); a.go('ms231')\n"
    "    a.L('mn231'); a.cs(6, S('x96_mainev230_off.txt')); a.inv(0x71, flag154, [6]); a.mr(8); a.b21(0x39, 8, 'aer'); a.c4(10, 0)\n"
    "    a.L('ms231')\n")
rep("    a.inv(0x71, g.M(ME, 'ev230', '(J)F'), [0, 1]); a.mr(9)\n",
    "    a.b21(0x39, 10, 'te231'); a.inv(0x71, g.M(ME, 'ev230', '(J)F'), [0, 1]); a.mr(9); a.go('cv231')\n"
    "    a.L('te231'); a.inv(0x71, g.M(ME, 'evt231', '(J)F'), [0, 1]); a.mr(9)\n"
    "    a.L('cv231')\n")
rep("app(a, 7, 6, 'X96_230 main ZSL EV offset x100=')", "app(a, 7, 6, 'X96_230/231 ZSL EV offset (main 3 / tele 5) x100=')")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
