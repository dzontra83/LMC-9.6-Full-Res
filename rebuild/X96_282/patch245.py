#!/usr/bin/env python3
"""X96_245 = X96_244 + highlight stretch with a shoulder (helper part; native: cfa187.c x245_hs, JNI X96Cfa187.x / v).
Owner 19:21-19:22 lamp test (log fcd8e416): the lamp face was clipped (37-39 k px) in the two shots where X96_119's
stretch ran (p99.9 228 / 221 -> 245) and intact (9 px) in the one where it did not (p99.9 241); the Bento ultrashort
frame made no visible difference (GCam plans it only ~1 EV shorter here). code_df now calls our X96Cfa187.x (same
curve up to p99.9, shoulder above it) when the defringe strength is 0; x96_hlshoulder245_off.txt keeps libtbin's N.x."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_245' in src: sys.exit('already patched for 245')
assert hashlib.sha256(src.encode()).hexdigest().startswith('839f8a9d'), 'expected the exact X96_244 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("""    a.c16(20, DFS)
    a.invr(0x77, g.M(NCL, 'x', '(JIIIIJIIIIII)I'), 7, 14); a.mr(4)
""", """    a.c16(20, DFS)
    # X96_245: our stretch with a shoulder (no clipped highlights) unless defringe is on or x96_hlshoulder245_off.txt
    a.c4(6, 0); a.b21(0x39, 20, 'oldx245')
    a.cs(4, S('x96_hlshoulder245_off.txt')); a.inv(0x71, flag154, [4]); a.mr(4); a.b21(0x39, 4, 'oldx245')
    a.c4(6, 1); a.invr(0x77, g.M('LX96Cfa187;', 'x', '(JIIIIJIIIIII)I'), 7, 14); a.mr(4); a.go('dx245')
    a.L('oldx245'); a.invr(0x77, g.M(NCL, 'x', '(JIIIIJIIIIII)I'), 7, 14); a.mr(4)
    a.L('dx245')
""")
rep("""    app(a, 2, 3, ' | X96_119 highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(5); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 5])
""", """    app(a, 2, 3, ' | X96_119 highlight stretch p99.9*1000+new='); a.b21(0x38, 6, 'oh245'); a.inv(0x71, g.M('LX96Cfa187;', 'v', '()I'), []); a.mr(5); a.go('ah245')
    a.L('oh245'); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(5)
    a.L('ah245'); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 5]); app(a, 2, 3, ' X96_245 shoulder='); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 6])
""")
rep("('n','(I)I',0x109,None),('t','(II)I',0x109,None)", "('n','(I)I',0x109,None),('x','(JIIIIJIIIIII)I',0x109,None),('v','()I',0x109,None),('t','(II)I',0x109,None)")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
