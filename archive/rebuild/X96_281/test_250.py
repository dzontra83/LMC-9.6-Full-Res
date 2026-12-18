#!/usr/bin/env python3
"""X96_250 (= 248 checks + automatic strong WB at viewfinder ISO >= 3200 without a marker, flag 128, 24 log values) host checks; base: X96_244 host checks (242 flags + neutral markers 32 / 64): crg212 (GCam's final RGB) composes the native c() flags with the GPU bit (16, off with
x96_gpunr242_off.txt) and the luma NR strength in bits 8-15 (Lmax 128, 205 with x96_lumanr242_strong.txt, 0 with
x96_lumanr242_off.txt; L = Lmax * (ISO - 400) / 1200 clamped), keeps X96_212's chroma strength and flags, and logs the
X96_242 GPU_NR line from n(0..16) only when n(24) != 0. Usage: python3 test_242.py classes5_242.dex"""
import sys
src = open(__file__.replace('test_250.py', 't223_base.py')).read()
src = src.replace("        elif op == 'const-string':", "        elif op == 'const/high16': R[r[0]] = int(re.search(r'(0x[0-9a-f]+)<<', a).group(1), 16) << 16\n        elif op == 'const-string':")
src = src.replace("        elif op == 'check-cast': pass\n", """        elif op == 'check-cast': pass
        elif op in ('or-int/lit8', 'or-int/lit16'): R[r[0]] = R[r[1]] | int(a.split(',')[-1].strip().lstrip('#+'))
        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]
        elif op == 'add-int': R[r[0]] = R[r[1]] + R[r[2]]
        elif op == 'const/high16':
            m_ = re.search(r'(0x[0-9a-f]+)<<16', a); R[r[0]] = int(m_.group(1), 16) << 16
        elif op in ('add-int/lit16',): R[r[0]] = R[r[1]] + int(a.split(',')[-1].strip().lstrip('#+'))
        elif op in ('mul-int/lit16', 'mul-int/lit8'): R[r[0]] = R[r[1]] * int(a.split(',')[-1].strip().lstrip('#+'))
        elif op in ('div-int/lit16', 'div-int/lit8'): x, y = R[r[1]], int(a.split(',')[-1].strip().lstrip('#+')); R[r[0]] = abs(x) // y * (1 if x >= 0 else -1)
        elif op == 'shl-int/lit8': R[r[0]] = R[r[1]] << int(a.split(',')[-1].strip().lstrip('#+'))
        elif op == 'sub-long/2addr': R[r[0]] = R[r[0]] - R[r[1]]
        elif op in ('div-long/2addr',): R[r[0]] = R[r[0]] // R[r[1]]
        elif op == 'long-to-int': R[r[0]] = int(R[r[1]])
        elif op == 'int-to-char': R[r[0]] = chr(R[r[1]]) if isinstance(R[r[1]], int) else R[r[1]]
""")
exec(src)
class Prw: pass
_c = call
def call(w, sig, v):
    if 'X96Cfa187;->c(' in sig: w.cc.append((v[-2], v[-1])); return 1234
    if 'X96Cfa187;->n(' in sig: return w.gpu if v[0] == 24 else 100 + v[0]
    if 'X96Cfa187;->d(' in sig: return 0
    if 'Lacquire;->on()' in sig: return 1
    if 'Lacquire;->getp' in sig or sig.endswith('getp()Ljava/util/Map;') : return w.props
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'Ljava/lang/Integer;->intValue' in sig: return int(v[0])
    return _c(w, sig, v)
ok = 0
def shot(iso, markers=(), gpu=777):
    w = World({'X96ID': '3', 'X96SVISO212': Integer(iso)}, markers=markers); w.cc = []; w.gpu = gpu; w.t = 0
    r = run(w, 'crg212', [0, 0, 8192, 6144, 3, 24576, 1, 3]); return w, r
for iso, markers, s, L, gbit in ((210, (), 0, 0, 16), (500, (), 0, 10, 16), (1000, (), 21, 64, 16), (1600, (), 85, 128, 16), (3200, (), 256, 128, 16),
                                 (1600, ('x96_lumanr242_strong.txt',), 85, 205, 16), (3200, ('x96_lumanr242_strong.txt',), 256, 205, 16),
                                 (1600, ('x96_lumanr242_off.txt',), 85, 0, 16), (1600, ('x96_gpunr242_off.txt',), 85, 0, 0)):
    w, r = shot(iso, markers)
    st_, fl = w.cc[0]
    base = (1 if s else 0) | 2 | 4 | 8
    exp = base | gbit | (L << 8)
    if gbit and iso >= 3200: exp |= (100 << 16) | 128                                       # X96_250 automatic strong WB
    assert (st_, fl) == (s, exp), (iso, markers, st_, fl, s, exp, w.logs); ok += 1
    gl = [l for l in w.logs if l.startswith('X96_242 GPU_NR')]
    assert len(gl) == 1 and gl[0].endswith(' '.join(str(100 + i) for i in range(24))), gl; ok += 1
    print(f'PASS ISO {iso} markers {markers or "(none)"} -> strength {st_} flags {fl:#x} (luma {L}), GPU_NR line logged')
w, r = shot(1600, (), gpu=0)
assert not [l for l in w.logs if l.startswith('X96_242')], w.logs; ok += 1
print('PASS n(24) == 0 (GPU path not asked): no X96_242 line')
pass
for markers, extra in ((('x96_neutral244_on.txt',), 32), (('x96_neutral244_strong.txt',), 64), (('x96_neutral244_on.txt', 'x96_neutral244_strong.txt'), 64),
                       (('x96_neutral244_on.txt', 'x96_gpunr242_off.txt'), 0)):
    w, r = shot(1600, markers); st_, fl = w.cc[0]
    gb = 0 if 'x96_gpunr242_off.txt' in markers else 16 | (128 << 8)
    exp = 1 | 2 | 4 | 8 | gb | extra
    assert fl == exp, (markers, fl, exp); ok += 1
    print(f'PASS ISO 1600 markers {markers} -> flags {fl:#x}')
pass
for markers, extra in ((('x96_wb247_on.txt',), 70 << 16), (('x96_wb247_strong.txt',), 100 << 16), (('x96_wb247_on.txt', 'x96_wb247_strong.txt'), 100 << 16),
                       (('x96_wb247_on.txt', 'x96_neutral244_on.txt'), (70 << 16) | 32), (('x96_wb247_on.txt', 'x96_gpunr242_off.txt'), 0)):
    w, r = shot(1600, markers); st_, fl = w.cc[0]
    gb = 0 if 'x96_gpunr242_off.txt' in markers else 16 | (128 << 8)
    exp = 1 | 2 | 4 | 8 | gb | extra
    assert fl == exp, (markers, hex(fl), hex(exp)); ok += 1
    print(f'PASS ISO 1600 markers {markers} -> flags {fl:#x}')
w, r = shot(210, ('x96_wb247_on.txt',)); st_, fl = w.cc[0]
assert fl == (2 | 4 | 8 | 16 | (70 << 16)), hex(fl); ok += 1; print(f'PASS ISO 210 x96_wb247_on.txt -> flags {fl:#x} (GPU path runs for the WB shift alone)')
for iso, markers, extra in ((3200, (), (100 << 16) | 128), (12800, (), (100 << 16) | 128), (3199, (), 0), (210, (), 0),
                            (12800, ('x96_wb247_off.txt',), 0), (12800, ('x96_wb247_strong.txt',), 100 << 16), (12800, ('x96_wb247_on.txt',), 70 << 16),
                            (12800, ('x96_wb247_off.txt', 'x96_wb247_strong.txt'), 0), (12800, ('x96_gpunr242_off.txt',), 0)):
    w, r = shot(iso, markers); st_, fl = w.cc[0]
    assert (fl >> 16) & 255 == (extra >> 16) & 255 and (fl & 128) == (extra & 128), (iso, markers, hex(fl), hex(extra)); ok += 1
    print(f'PASS ISO {iso} markers {markers or "(none)"} -> WB {(fl >> 16) & 255} auto {bool(fl & 128)} (flags {fl:#x})')
print(ok, 'X96_250 checks PASS')
