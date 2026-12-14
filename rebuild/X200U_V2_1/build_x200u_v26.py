#!/usr/bin/env python3
"""X200U V2.6 = V2.4 + (V2.5 with the toast moved: V2.5 showed it at the shutter replay, before GCam's HDR+e capture had
all its frames; owner video 2026-12-14 20:48). V2.5 = V2.4 + the X300 line's noise / sharpness defaults (357 / 360 / 364) + the X96_365 done toast.
Owner 2026-12-14: "update X200 Ultra with new goodies ... all the goodies that are set for noise model, everything you
can add". V2.4 is built from the X96_174 + 281 sources, so only what exists there is changed:
1. 267 (ZSL noise profile scaled by frame / viewfinder ISO) OFF by default, as X96_357: marker renamed to
   x96_noiseiso267_on.txt, nzw267 pc 6 if-nez -> if-eqz.
2. 243 (HDR+e daylight noise S x0.40 O x0.25) OFF by default, as X96_357: x96_hdrenoise243_on.txt, apply pc 2302.
   131 (HDR+e x0.5, = the X300 line's 242) unchanged, as on the X300.
3. 154 ZSL noise cut (S x0.38 O x0.22) removed, as X96_360: apply pc 2183 / 2206 const-wide -> 1.0; log renamed.
4. GR1 per-ISO Sabre sharpness (sh219, all lenses) x1.15 / x1.075 / x1.00 -> x1.05 / x1.025 / x1.00, as X96_364.
5. Done toast, as X96_365: X2Switch.take (called by next150 once per frame GCam asks for) counts per shot (per X2ready
   queue); at the count GCam needs (HDR+e: X96PSZ, its payload plan; HDR+ / ZSL: LMC ZSL frames + 2, cap 28) it posts
   new X2Replay(null) on the shutter button (View.post). X2Replay.run with a null shutter = toast only ("Captured - you
   can move the phone", context by reflection: ShutterButton.getContext()); a real replay first remembers its shutter
   (X2T6S). No new method ids. Off: Download/x96_donetoast365_off.txt. No toast if GCam asks for fewer frames.
Marker: the per-shot log "X200U V2 keys set" reads "X200U V2.6 keys set".
Parent: exact X200U V2.4 unsigned APK. Only classes5.dex changes.
Usage: python3 build_x200u_v26.py XENIUS_X200U_V24_UNSIGNED.apk XENIUS_X200U_V26_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'e587ec5e9165a9d2ef0a1e5d420443e7ed4bb40151a6950a7a05fdc3cd6aee0d', 'parent is not exact X200U V2.4'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402
V23DEX = 'e3876f972ad7f974dd1bf7278ad970f3e2babde4fde0159e42c5798ebd0d4fa0'
assert hashlib.sha256(d.b).hexdigest() == V23DEX
def MI(c, n, sig):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and m[2] == sig]; assert len(r) == 1, (c, n, sig); return r[0]
TI = lambda t: d.types.index(t)
S = d.strings.index
PROPS = MI('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
FLAG, LG = MI('Lacquire;', 'flag154', '(Ljava/lang/String;)Z'), MI('Lacquire;', 'lg', '(Ljava/lang/String;)V')
APPLY, NZW, SH = MI('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'), MI('Lacquire;', 'nzw267', '(DI)D'), MI('Lacquire;', 'sh219', '(I)V')
RUN = MI('LX2Replay;', 'run', '()V')
GCLS = MI('Ljava/lang/Object;', 'getClass', '()Ljava/lang/Class;')
GMETH = MI('Ljava/lang/Class;', 'getMethod', '(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;')
MINV = MI('Ljava/lang/reflect/Method;', 'invoke', '(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;')
MKT = MI('Landroid/widget/Toast;', 'makeText', '(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;')
SHOW = MI('Landroid/widget/Toast;', 'show', '()V')
TCTX, TCLSA, TOBJA = TI('Landroid/content/Context;'), TI('[Ljava/lang/Class;'), TI('[Ljava/lang/Object;')
O267, O243, O154 = 'x96_noiseiso267_off.txt', 'x96_hdrenoise243_off.txt', 'X96_154 ZSL noise S x0.38 O x0.22 (experimental)'
N267, N243, N154 = 'x96_noiseiso267_on.txt', 'x96_hdrenoise243_on.txt', 'X96_360 ZSL noise cut removed (154): S x1.0 O x1.0'
OKEY, NKEY = 'X200U V2 keys set: 1=1, 33=2, 40=1', 'X200U V2.6 keys set: 1=1, 33=2, 40=1'
TOFF, TMSG, TLOG, GCX = 'x96_donetoast365_off.txt', 'Captured - you can move the phone', 'X200U V2.6 done toast shown', 'getContext'
TPOST, KQ, KN, KS = 'X200U V2.6 GCam has every frame it needs: done toast posted', 'X2T6Q', 'X2T6N', 'X2T6S'
NEW = [N267, N243, N154, NKEY, TOFF, TMSG, TLOG, TPOST, KQ, KN, KS]
for k in NEW: assert k not in d.strings, k
assert GCX in d.strings
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
for o, n in ((O267, N267), (O243, N243), (O154, N154), (OKEY, NKEY)): p.remap[S(o)] = p.SI[n]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def W(mi): co = d.codes[mi]; return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))))
def RIO(mi): return s.unpack_from('<HHH', d.b, d.codes[mi])
def F(c, n):
    r = [i for i, (cc, t, nn) in enumerate(oldfields) if d.types[cc] == c and nn == n]; assert len(r) == 1, (c, n); return r[0]
for o in (O267, O243, O154, OKEY):
    assert len({mi for mi in d.codes for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))) if x[0] & 255 == 0x1a and x[1] == S(o)}) == 1, o
# 1. 267 off by default
on = W(NZW); assert on[0] == [0x001a, S(O267)] and on[2][1] == FLAG and on[5] == [0x000a] and on[6][0] == 0x0039
p.REPL[NZW] = {6: [0x0038, on[6][1]]}
# 2. 243 off by default; 3. 154 factors 1.0
oa = W(APPLY)
assert oa[2296] == [0x061a, S(O243)] and oa[2298][1] == FLAG and oa[2301] == [0x070a] and oa[2302][0] == 0x0739
ONE = [0x3ff0000000000000 >> (16 * k) & 0xffff for k in range(4)]
assert oa[2183] == [0x0018] + [0x3FD851EB851EB852 >> (16 * k) & 0xffff for k in range(4)]   # 0.38
assert oa[2206] == [0x0018] + [0x3FCC28F5C28F5C29 >> (16 * k) & 0xffff for k in range(4)]   # 0.22
assert oa[2243] == [0x001a, S(O154)]
p.REPL[APPLY] = {2302: [0x0738, oa[2302][1]], 2183: [0x0018] + ONE, 2206: [0x0018] + ONE}
# 4. sh219 per-ISO x1.15 / x1.075 -> x1.05 / x1.025
oh = W(SH); assert oh[36] == [0x0213, 1150] and oh[42] == [0x0213, 1075] and oh[48] == [0x0213, 1000]
p.REPL[SH] = {36: [0x0213, 1050], 42: [0x0213, 1025]}
# 5. toast: X2Replay.run (regs 4 -> 8: this v3 -> v7, copied back to v3 first)
MGET = MI('Ljava/util/Map;', 'get', '(Ljava/lang/Object;)Ljava/lang/Object;')
MPUT = MI('Ljava/util/Map;', 'put', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
IVO, NRI, LONGV = MI('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), MI('Ljava/lang/Integer;', 'intValue', '()I'), MI('Ljava/lang/Long;', 'longValue', '()J')
HE, ZSL, VPOST = MI('Lacquire;', 'he', '()Z'), MI('Lmod/add;', 'setZSLFrames', '()I'), MI('Landroid/view/View;', 'post', '(Ljava/lang/Runnable;)Z')
RINIT, TAKE = MI('LX2Replay;', '<init>', '(Lcom/google/android/apps/camera/ui/shutterbutton/ShutterButton;)V'), MI('LX2Switch;', 'take', '(Lprw;)Lpng;')
TINT, TLNG, TVIEW, TREP = TI('Ljava/lang/Integer;'), TI('Ljava/lang/Long;'), TI('Landroid/view/View;'), TI('LX2Replay;')
SHUT = F('LX2Replay;', 'shutter')
orr = W(RUN); assert RIO(RUN) == (4, 1, 3) and orr[0] == [0x3054, SHUT] and orr[11][0] & 255 == 0x6e
t = p.A()
t.e(0x07 | 3 << 8 | 7 << 12)                                                   # move-object v3, v7
t.e(0x54 | 0 << 8 | 7 << 12, SHUT); t.inv(0x71, PROPS); t.mr(1, 2); t.cs(2, KS)
t.ifz(0, 'toast')
t.inv(0x72, MPUT, 1, 2, 0); t.go('real')                                       # real replay: remember the shutter
t.label('toast')
t.inv(0x72, MGET, 1, 2); t.mr(0, 2); t.ifz(0, 'ret')
t.inv(0x6e, GCLS, 0); t.mr(1, 2); t.cs(2, GCX); t.c(4, 0); t.e(0x23 | 5 << 8 | 4 << 12, TCLSA)
t.inv(0x6e, GMETH, 1, 2, 5); t.mr(1, 2); t.e(0x23 | 5 << 8 | 4 << 12, TOBJA)
t.inv(0x6e, MINV, 1, 0, 5); t.mr(1, 2); t.cast(1, TCTX)
t.cs(2, TMSG); t.c(4, 1); t.inv(0x71, MKT, 1, 2, 4); t.mr(5, 2); t.inv(0x6e, SHOW, 5)
t.cs(2, TLOG); t.inv(0x71, LG, 2)
t.label('ret'); t.e(0x0e)
t.label('real')
p.IN[RUN] = {0: t}; p.REGS[RUN] = 8
# X2Switch.take: count GCam's frame requests per shot (regs 6 -> 12: prw v5 -> v11, copied back to v5 first)
ot = W(TAKE); assert RIO(TAKE) == (6, 1, 3) and ot[0] == [0x0071, PROPS, 0] and ot[4] == [0x011a, S('X2ready')] and ot[37] == [0x2071, MI('Lacquire;', 'map148', '(Lprw;Lpng;)V'), 0x45]
k = p.A()
k.e(0x07 | 5 << 8 | 11 << 12)                                                  # move-object v5, v11
k.cs(0, TOFF); k.inv(0x71, FLAG, 0); k.mr(1); k.ifz(1, 'orig', 0x39)
k.inv(0x71, PROPS); k.mr(0, 2); k.cs(1, 'X2ready'); k.inv(0x72, MGET, 0, 1); k.mr(2, 2); k.ifz(2, 'orig')
k.c(4, 0); k.cs(1, KQ); k.inv(0x72, MGET, 0, 1); k.mr(3, 2); k.if2(0x33, 3, 2, 'new')
k.cs(1, KN); k.inv(0x72, MGET, 0, 1); k.mr(3, 2); k.ifz(3, 'count'); k.cast(3, TINT); k.inv(0x6e, NRI, 3); k.mr(4); k.go('count')
k.label('new'); k.inv(0x72, MPUT, 0, 1, 2)
k.label('count'); k.e(0xd8 | 4 << 8, 4 | 1 << 8); k.cs(1, KN); k.inv(0x71, IVO, 4); k.mr(3, 2); k.inv(0x72, MPUT, 0, 1, 3)
k.inv(0x71, HE); k.mr(6); k.ifz(6, 'zsl')
k.cs(1, 'X96PSZ'); k.inv(0x72, MGET, 0, 1); k.mr(3, 2); k.iof(6, 3, TLNG); k.ifz(6, 'orig')
k.cast(3, TLNG); k.inv(0x6e, LONGV, 3); k.mr(6, 1); k.e(0x84 | 6 << 8 | 6 << 12); k.go('cmp')
k.label('zsl'); k.inv(0x71, ZSL); k.mr(6); k.ifz(6, 'orig', 0x3d); k.e(0xd8 | 6 << 8, 6 | 2 << 8)
k.c(7, 28); k.if2(0x37, 6, 7, 'cmp'); k.c(6, 28)
k.label('cmp'); k.if2(0x33, 4, 6, 'orig')
k.cs(1, KS); k.inv(0x72, MGET, 0, 1); k.mr(3, 2); k.ifz(3, 'orig'); k.cast(3, TVIEW)
k.e(0x22 | 8 << 8, TREP); k.c(9, 0); k.inv(0x70, RINIT, 8, 9); k.inv(0x6e, VPOST, 3, 8)
k.cs(1, TPOST); k.inv(0x71, LG, 1)
k.label('orig')
p.IN[TAKE] = {0: k}; p.REGS[TAKE] = 12
users = {mi for o in (OKEY,) for mi in d.codes for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))) if x[0] & 255 == 0x1a and x[1] == S(o)}
CHANGED = {NZW, APPLY, SH, RUN, TAKE}
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    if i not in CHANGED:
        oo = d.codes[i]; n = d.u4(oo + 12); mapped = []
        for j, x in d.ins(list(s.unpack_from('<%dH' % n, d.b, oo + 16))):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert list(s.unpack_from('<%dH' % s.unpack_from('<I', helper, o + 12)[0], helper, o + 16)) == mapped, hex(i)
print('PASS classes5: methods equal; only nzw267, apply, sh219, X2Replay.run, X2Switch.take changed (+ renamed strings)')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0]
     .replace('assert entry.flag_bits==0 and i.flag_bits==0', 'assert entry.flag_bits & ~0x800 == 0 and i.flag_bits & ~0x800 == 0'))
NEWDATA = {'classes5.dex': helper}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEWDATA: header(dst, i); dst.writestr(i, NEWDATA[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEWDATA.get(i.filename, None) or (i.filename not in NEWDATA and dst.read(i.filename) == src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
(D / 'base.dex').unlink()
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
