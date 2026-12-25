"""X96_478. patch5(dir): classes5 of 477 as smali, every spot matched exactly once.
  merge   X96Merge478, X96Text478 (new); sq217: its switches go through X96Merge478.mode, the three old marker files for our merge kernel (240: stretch, fit, 3x3 / 477) leave
  timer   X96Timer475 compiled again: counts photos in work also when the log is off, and says so (busy)
patch_lib(bytes): libx96cfa187.so of 477, four texts only: the merge shader (same length, filled up with line ends) and the three lines that the switches 64, 128 and 512 put in front of it"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE / 'java'))
from gen import fitted
from patch467 import Text
SIZE = 5410
OLD, NEW, SAME = ('X96Timer475',), ('X96Merge478', 'X96Merge478$Frame', 'X96Text478'), ('X96Clean473', 'X96Keys473', 'X96Keys473$Place', 'X96Fast476', 'X96Tele477')
MARK477 = 'GR1: our merge shader reads every texel once, same formulas (off: x96_fastmerge477_off.txt, then restart), and the graphics chip is not kept waiting for the next frame;'
MARK = ('GR1: the phone tries eight ways of writing our merge kernel once and uses the fastest one that comes out right (log: X96_478 merge test; x96_fastmerge477_off.txt: always the old one),'
        ' and the graphics chip is not kept waiting for the next frame;')
# what the library writes for a switch: 16 characters from a constant (replaced here), the rest from its code (as it is)
LINES = {b'#define X96_ALON': b'#define X96A 1//', b'#define X96_GLIN': b'#define X96B 1//', b'#define X96_O 1\n': b'#define X96C  1\n'}
LIB = 'lib/arm64-v8a/libx96cfa187.so'
# GCam's merge program as the phone uses it (length and FNV-1a as in its log line X96_240 SABRE_CAPTURE), pieces of its library: file offset, length
PIECE = (0x63af08, 322, 0x5fb4c0, 59, 0x60b41b, 64, 0x60b45c, 64, 0x525766, 75, 0x5fb4fc, 172, 0x51621d, 118, 0x5066d0, 92, 0x4b4435, 94, 0x5257c7, 99, 0x66aff3, 1845, 0x4f4768, 73, 0x564f36, 547, 0x5b4f6e, 4393, 0x67c5e9, 5296, 0x5c6a5c, 1898)
FNV = 0xd31eec43


def shader(): return fitted('X96_478')


def PRE(w): return ('#define X96A 1//G 1.0\n' if w & 1 else '') + ('#define X96B 1// 0.0\n#define X96_CLIN 0.0\n' if w & 2 else '') + ('#define X96C  1\n' if w & 4 else '')


def gcam_program(path):
    s = '#version 310 es\n'
    with open(path, 'rb') as f:
        for i in range(0, len(PIECE), 2): f.seek(PIECE[i]); s += f.read(PIECE[i + 1]).decode('latin-1')
    h = 0x811c9dc5
    for c in s: h = ((h ^ ord(c)) * 16777619) & 0xffffffff
    assert h == FNV; return s


def program(s, pre, text):
    """GCam's merge program with ours put in, as x217_rewrite does it and X96Merge478 for its test"""
    def one(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
    s = one(s, 'void SampleNeighborhoodRBF(', 'void X96NatSampleNeighborhoodRBF('); i = s.index('void main()'); m = s[i:]
    for a, b in (('texture(rejection_texture, zoomed_tc)', 'texture(rejection_texture, zoomed_tc + x96_sh)'), ('vec2 flow_tc = zoomed_tc *', 'vec2 flow_tc = (zoomed_tc + x96_sh) *'),
                 ('texture(kernel_covariance_texture, sampl_uv)', 'texture(kernel_covariance_texture, sampl_uv + x96_sh)'), ('SampleNeighborhoodRBF(sampl_uv, covariance,', 'x96_fw = frame_weight; SampleNeighborhoodRBF(sampl_uv, covariance,')): m = one(m, a, b)
    return s[:i] + 'float x96_fw = 1.0;\n#define X96_FWMIN 0.95\n#define x96_sh (vec2(0.5) * tex_size.zw)\n' + pre + text + '\n' + m


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_478' not in a.t; text = lambda k: (HERE / 'smali' / (k + '.smali')).read_text()
    for k in SAME: assert (d / (k + '.smali')).read_text() == text(k), k
    for k in OLD: assert (d / (k + '.smali')).exists() and (d / (k + '.smali')).read_text() != text(k); (d / (k + '.smali')).write_text(text(k))
    for k in NEW: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text(text(k))
    m = re.search(r'^\.method public static sq217\(\)V\n.*?^\.end method\n', a.t, re.S | re.M); f = m[0]
    for name, bit in ('x96_gr1stretch240_off.txt', '0x40'), ('x96_gr1fit240_off.txt', '0x80'), ('x96_fastmerge477_off.txt', '0x200'):
        p = re.compile(r'    const-string v0, "%s"\n\n    invoke-static \{v0\}, Lacquire;->flag154\(Ljava/lang/String;\)Z\n\n    move-result v0\n\n    if-eqz v0, (:\w+)\n\n    or-int/lit16 v1, v1, %s\n\n    \1\n' % (re.escape(name), bit))
        k = p.findall(f); assert len(k) == 1 and len(re.findall(re.escape(k[0]) + r'\b', f)) == 2, name; f = p.sub('', f)
    call = '    invoke-static {v1}, LX96Cfa187;->s(I)I\n'; assert f.count(call) == 1; f = f.replace(call, '    invoke-static {v1}, LX96Merge478;->mode(I)I\n\n    move-result v1\n\n' + call)
    old = '64 stretch off, 128 fit off, 256 dump sources, 512 merge 3x3, 0 off)'; assert f.count(old) == 1; f = f.replace(old, '256 dump sources, 64 + 128 + 512 which text of our merge kernel X96_478, 0 off)')
    a.t = a.t[:m.start()] + f + a.t[m.end():]
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and m[0].count('X96_477 ' + MARK477) == 1
    a.t = a.t.replace(m[0], m[0].replace('X96_477 ' + MARK477, 'X96_478 ' + MARK).replace(MARK + ' 85 mm:', MARK + ' X96_477 85 mm:')); a.save()


def patch_lib(b):
    old, new = (fitted(k).encode('ascii') for k in ('X96_477', 'X96_478')); assert len(old) == len(new) == SIZE and b.count(old) == 1 and new[-2:] == b'\n\n' and b'\0' not in new; i = b.index(old); assert b[i - 1] == b[i + SIZE] == 0
    o = b[:i] + new + b[i + SIZE:]
    for p, q in LINES.items(): k = [m.start() for m in re.finditer(re.escape(p), b) if m.start() < 0x1000]; assert len(k) == 1 and k[0] % 16 == 0 and len(p) == len(q) == 16, p; o = o[:k[0]] + q + o[k[0] + 16:]
    assert len(o) == len(b); return o
