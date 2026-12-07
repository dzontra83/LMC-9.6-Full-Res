#!/usr/bin/env python3
"""X96_264 helper part (owner 19:10: "do 1 and 3; I deleted all the txt from Download; clean up obsolete things in the code").

1) Spare frames released as soon as GCam has every planned frame (HDR+e). A burst captures GCam's plan + 3 spare frames
   (157 TRIM) and paced replacements; unused ones stayed in memory (96 MB each) until the next shot's reset.
   spare264(gen): called by next150 after each 50 MP frame GCam takes from the current burst; when GCam has taken all
   X96PSZ planned frames, the queued unused frames (X96Q) and the unmatched ones (X96PENDING150) are closed and further
   paced captures stop (X96N = 0). Log 'X96_264 SPARE ...'. ZSL is not touched (its count is GCam's ZSL buffer size,
   not the plan). Off: Download/x96_spare264_off.txt.
2) Obsolete code removed:
   - 257 warm-up (warm257 + its call), 260 wait260, 262 wait / frame tracking / previous-run logcat (alive262, hold262,
     live262, wait262, dump262, prev262 + calls); fi() is the locked fire150 again (no fiL262 wrapper).
   - Markers of old experiments (MARKERS.md 'retire?'; the owner deleted every marker file): their checks are gone and
     the default path is fixed; branches only those markers reached are deleted.
     x96_sabreforcequad217_on, x96_bento_ersr201_on, x96_tcr_legacy182, x96_pace199_off, x96_pace154, x96_pace16,
     x96_hdrpace155, x96_ersrpace156, x96_telepace157, x96_trim156, x96_bracket156, x96_telebracket158, x96_telexp157,
     x96_exp153, x96_tone153, x96_noise153, x96_zslplan186_off, x96_grmeter187_off, x96_still_af156, x96_tele_af159,
     x96_ersr_ev_on215, x96_gr_exp173, x96_exif162, x96_portrait163, x96_clamp_probe, x96_meta_hdr, x96_meta_legacy."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_264' in src: sys.exit('already patched for 264')
assert hashlib.sha256(src.encode()).hexdigest().startswith('8b92aad71518'), 'expected the exact X96_263 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a[:110]); src = src.replace(a, b)
def cut_block(start, end_contains):
    """delete whole lines from the line starting with `start` through the first later line containing `end_contains`"""
    global src
    L = src.split('\n'); i = [k for k, l in enumerate(L) if l.startswith(start)]
    assert len(i) == 1, (start, i); i = i[0]
    j = next(k for k in range(i, len(L)) if end_contains in L[k])
    del L[i:j + 1]; src = '\n'.join(L)

# ---- 2a. 257 / 260 / 262 leftovers ----
rep("    a.inv(0x71, g.M(ME, 'warm257', '()V'), [])   # X96_257: 50 MP warm-up once per session\n", "")
cut_block("    # X96_257: warm257(): one 50 MP still request", "code_warm257=")
cut_block("    # X96_260: wait260(): while avail", "code_wait260=")
cut_block("    # ---- X96_262 ----", "code_prev262=")
rep("a.inv(0x71,g.M(ME,'hold262','('+IMG+')V'),[3]); ", "")
rep("    a.inv(0x71,g.M(ME,'prev262','('+OBJ+'I)V'),[11,10])   # X96_262\n", "")
rep("('fiL262', '(' + OBJ + OBJ + ')V', 0x9, code_fi), ('fi', '(' + OBJ + OBJ + ')V', 0x9, code_fi262), ",
    "('fi', '(' + OBJ + OBJ + ')V', 0x9, code_fi), ")
rep("('warm257','()V',0x9,code_warm257), ", "")
rep("('wait260','()V',0x9,code_wait260), ", "")
rep("('alive262','('+IMG+')Z',0x9,code_alive262), ('hold262','('+IMG+')V',0x9,code_hold262), "
    "('live262','()I',0x9,code_live262), ('wait262','()V',0x9,code_wait262), ('dump262','('+STR+'J)V',0x9,code_dump262), "
    "('prev262','('+OBJ+'I)V',0x9,code_prev262), ", "")

# ---- 2b. retired markers: check removed, default kept ----
# present-only branches (if-nez): the check goes
for s in ["a.cs(5, S('x96_pace199_off.txt')); a.inv(0x71, flag154, [5]); a.mr(2); a.b21(0x39, 2, 'pace199')\n    ",
          "a.cs(4,S('x96_pace154.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[4]); a.mr(4); a.b21(0x39,4,'legacy155')\n    ",
          "a.cs(4,S('x96_pace16.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[4]); a.mr(4); a.b21(0x39,4,'mid155')\n    ",
          "a.cs(4,S('x96_hdrpace155.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'legacy155')\n    ",
          "a.cs(4,S('x96_ersrpace156.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'legacy155')\n    ",
          "a.cs(4,S('x96_telepace157.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'legacy155')\n    ",
          "a.cs(3,S('x96_trim156.txt')); a.inv(0x71,flag154,[3]); a.mr(3); a.b21(0x39,3,'trimdone157')\n    ",
          "a.cs(1,S('x96_bracket156.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'oldratio157')\n    ",
          "a.cs(0,S('x96_telebracket158.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'off'); ",
          "a.cs(1,S('x96_telexp157.txt')); a.inv(0x71,flag154,[1]); a.mr(0); a.b21(0x39,0,'no'); ",
          "a.cs(8, S('x96_exp153.txt')); a.inv(0x71, flag154, [8]); a.mr(8); a.b21(0x39, 8, 'zold154')\n    ",
          "a.cs(0, S('x96_tone153.txt')); a.inv(0x71, flag154, [0]); a.mr(0); a.b21(0x39,0,'liftend154')\n    ",
          "a.cs(1,S('x96_zslplan186_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'k_disabled')\n    ",
          "a.cs(0,S('x96_still_af156.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'afdone156')\n    ",
          "a.cs(0,S('x96_tele_af159.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'afdone156')\n    ",
          "a.cs(1,S('x96_gr_exp173.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,reject)\n        ",
          "a.cs(0,S('x96_exif162.txt')); a.inv(0x71,g.M(ME,'marker153','('+STR+')Z'),[0]); a.mr(0); a.b21(0x39,0,'r')",
          "a.cs(0,S('x96_portrait163.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')\n    ",
          "; a.cs(0,S('x96_tcr_legacy182.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'no')",
          "; a.cs(0,S('x96_meta_legacy.txt')); a.inv(0x71,marker153,[0]); a.mr(0); a.b21(0x39,0,'orig')"]:
    rep(s, "")
# their now-unreachable branches
rep("    a.L('mid155'); a.c16(1,12); a.c16(4,16); a.b21(0x38,6,'z16_156'); a.cs(3,S('X96_158 PACE base initial=16 paced=12 total=28 auto eligible rear HDR+E')); a.go('set155')\n"
    "    a.L('z16_156'); a.cs(3,S('X96_158 PACE base initial=16 paced=12 total=28 auto eligible rear ZSL')); a.go('set155')\n", "")
rep("    a.L('oldratio157'); a.raw(0x16 | 10<<8,2); a.raw(0xbd | 10<<8 | 4<<12); a.raw(0x16 | 4<<8,3); a.raw(0xbd | 4<<8 | 2<<12); a.raw(0x31 | 1<<8,10 | 4<<8); a.b21(0x3c,1,'reject157_long_above_max')\n", "")
rep("    a.L('zold154'); a.raw(0xda | 0 << 8, 0 | 17 << 8); a.raw(0xdb | 0 << 8, 0 | 20 << 8)\n", "")
rep("        a.cs(6, S('x96_noise153.txt')); a.inv(0x71, flag154, [6]); a.mr(7); a.b21(0x39, 7, 'nzold154')\n", "")
rep("        a.go('nzr'); a.L('nzold154')\n        nzloop('', (0x999A, 0x9999, 0x9999, 0x3FD9), (0, 0, 0, 0x3FD0),\n"
    "               'X96_137 ZSL noise model S x0.40 O x0.25 (legacy control)')\n        a.go('nzr')\n", "        a.go('nzr')\n")
rep("    for reason in ('disabled','manual',", "    for reason in ('manual',")
# opt-in markers (if-eqz to the default path): straight to the default
rep("a.cs(0,S('x96_sabreforcequad217_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'nf'); a.raw(0xde|1<<8,1|2<<8)\n    a.L('nf'); ", "")
rep("a.cs(0,S('x96_bento_ersr201_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r'); a.L('gr201')", "a.go('r'); a.L('gr201')")
rep("a.cs(1,S('x96_grmeter187_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'on187'); a.cs(1,S('X96_187 GR_METER disabled by marker')); a.inv(0x71,lg,[1]); a.go('r'); a.L('on187')", "")
rep("    a.cs(1,S('x96_ersr_ev_on215.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'ev202done')   # X96_215: opt-in\n"
    "    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(8); a.raw(0x16|10<<8,6); a.raw(0xbd|8<<8|10<<12); a.raw(0x16|10<<8,10); a.raw(0xbe|8<<8|10<<12)\n"
    "    a.inv(0x71,lvo,[8,9]); a.mro(6); a.cs(1,S('X96_202 ER/SR ZSL exposure x0.6 (-0.74 EV, ISO kept)')); a.inv(0x71,lg,[1])\n", "")
rep("a.b21(0x38,0,'zsl'); a.cs(0,S('x96_meta_hdr.txt')); a.inv(0x71,marker153,[0]); a.mr(0); a.b21(0x38,0,'orig'); a.L('zsl')",
    "a.b21(0x39,0,'orig')")
# clamp probe: marker-only dry run -> method returns at once
L = src.split('\n'); k = [i for i, l in enumerate(L) if "S('x96_clamp_probe.txt')" in l]; assert len(k) == 1; k = k[0]
assert L[k + 1].lstrip().startswith("a.cs(0,S('X96_161 CLAMP_PROBE synthetic") and "CLAMP_PROBE PASS" in L[k + 3] and "a.L('bad')" in L[k + 4]
L[k - 2:k + 5] = ["    a=A(); a.L('t0'); a.L('t1'); a.L('ret'); a.raw(0x0e)   # X96_264: clamp probe marker retired"]
src = '\n'.join(L)

# ---- 1. spare264 ----
rep("a.inv(0x71,g.M(ME,'take150','('+OBJ+PRW+')'+PNG),[2,10]); a.mro(1); a.b21(0x39,1,'got')",
    "a.inv(0x71,g.M(ME,'take150','('+OBJ+PRW+')'+PNG),[2,10]); a.mro(1); a.b21(0x39,1,'got264')")
rep("    a.L('got'); a.raw(0x11|1<<8); a.L('none'); a.cs(1,S('X96_150 NO_MATCH",
    "    a.L('got264'); a.inv(0x71,g.M(ME,'spare264','('+OBJ+')V'),[2])   # X96_264\n"
    "    a.L('got'); a.raw(0x11|1<<8); a.L('none'); a.cs(1,S('X96_150 NO_MATCH")
rep("    for k in ('X96GEN150','X96CB148',", "    for k in ('X96TAKEN264','X96GEN150','X96CB148',")
CODE = r"""
    # X96_264: spare264(gen v10): after each frame GCam takes from the current HDR+e burst; once it has all X96PSZ
    #   planned frames, close the unused queued / unmatched 50 MP frames and stop paced captures.
    a=A(); a.L('t0')
    a.cs(0,S('x96_spare264_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96GEN150')); a.inv(0x72,mget,[1,2]); a.mro(3); a.b22(0x33,3,10,'r')
    a.cs(2,S('X96PSZ')); a.inv(0x72,mget,[1,2]); a.mro(3); a.iof(4,3,tLNG); a.b21(0x38,4,'r'); a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(4); a.raw(0x84|4<<8|4<<12)
    a.cs(2,S('X96TAKEN264')); a.inv(0x72,mget,[1,2]); a.mro(3); a.c4(6,0); a.b21(0x38,3,'inc'); a.t21(0x1f,3,tINT2); a.inv(0x6e,ivl,[3]); a.mr(6)
    a.L('inc'); a.raw(0xd8|6<<8,6|1<<8); a.inv(0x71,ivo,[6]); a.mro(3); a.inv(0x72,mput,[1,2,3])
    a.b22(0x33,6,4,'r')
    a.c4(7,0)
    a.cs(2,S('X96Q')); a.inv(0x72,mget,[1,2]); a.mro(3); a.b21(0x38,3,'pend'); a.t21(0x1f,3,tCLQ)
    a.L('ql'); a.inv(0x6e,clqp,[3]); a.mro(8); a.b21(0x38,8,'pend'); a.t21(0x1f,8,tPNG); a.inv(0x6e,pngc,[8]); a.raw(0xd8|7<<8,7|1<<8); a.go('ql')
    a.L('pend'); a.cs(2,S('X96PENDING150')); a.inv(0x72,mget,[1,2]); a.mro(3); a.b21(0x38,3,'stop'); a.t21(0x1f,3,tCLQ)
    a.L('pl'); a.inv(0x6e,clqp,[3]); a.mro(8); a.b21(0x38,8,'stop'); a.t21(0x1f,8,g.T(IMG)); a.inv(0x6e,imc,[8]); a.raw(0xd8|7<<8,7|1<<8); a.go('pl')
    a.L('stop'); a.c4(8,0); a.inv(0x71,ivo,[8]); a.mro(8); a.cs(2,S('X96N')); a.inv(0x72,mput,[1,2,8])
    a.t21(0x22,9,tSB); a.inv(0x70,sbi,[9]); app(a,9,2,'X96_264 SPARE GCam took all '); a.inv(0x6e,sbI,[9,4])
    app(a,9,2,' planned frames: '); a.inv(0x6e,sbI,[9,7]); app(a,9,2,' unused 50 MP frame(s) released now, paced captures stopped')
    a.inv(0x6e,sbt,[9]); a.mro(9); a.inv(0x71,lg,[9])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_spare264=(11,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('crash261','('+OBJ+')V',0x9,code_crash261), ", "('crash261','('+OBJ+')V',0x9,code_crash261), ('spare264','('+OBJ+')V',0x9,code_spare264), ")
for gone in ('warm257', 'wait260', 'wait262', 'hold262', 'live262', 'alive262', 'dump262', 'prev262', 'fiL262',
             'x96_pace154', 'x96_exp153', 'x96_noise153', 'x96_tone153', 'x96_meta_hdr', 'x96_clamp_probe', 'x96_trim156'):
    assert gone not in src, gone
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
