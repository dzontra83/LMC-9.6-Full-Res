"""Host check for X9U_022 on the phone model of ../X9U_021/verify021.py: photos of all lenses as in 021; RamPatcher.NoiseModelLock itself: which bytes go to the two places where GCam's merge asks for the depth of a frame.
python3 verify022.py SMALI5_021 SMALI5_022 SMALI4_022 GCAM_SMALI..."""
import re, shutil, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018', 'X9U_019', 'X9U_020', 'X9U_021': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
from verify021 import *
import verify018 as V, verify021 as N
A1, A2 = 0x34974dc, 0x3497c10; FIX, STOCK = {A1: '28008052', A2: '08028052'}, {A1: '680A40B9', A2: '680A40B9'}      # mov w8, 1 / mov w8, 16; ldr w8, [x19, 8]


def patcher(P5, folder4):
    """X96Phone on the phone model + RamPatcher of classes4"""
    t = Path(tempfile.mkdtemp())
    for n in 'RamPatcher.smali', 'RamPatcher$1.smali': shutil.copy(Path(folder4) / 'com' / n, t)
    extra = VM(t); shutil.rmtree(t)

    class K(P5):
        raw = {}; fix = 1; full = 1; same = None
        def __init__(s, *a, **k): super().__init__(*a, **k); s.wrote = {}; s.m.update(extra.m); s.super.update(extra.super); s.static.update(extra.static); s.fields.update(extra.fields)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if name == 'PatchBytesToo' and cls == 'Lcom/RamPatcher;': s.wrote[v[1]] = v[2]; return
            if name in ('xPatchSet', 'Patch') and cls == 'Lcom/RamPatcher;': return
            if cls == 'Lmod/Fix/Pref;' and name == 'MenuValueLens': return s.fix if v[0] == 'lib_merge3_sabre_fix_key' else s.raw.get(s.slot, 0) if v[0] == 'raw_key' else 0
            if cls == 'Lacquire;' and name == 'on' and s.same is not None: return s.full
            if s.same is not None and name in ('forName', 'newInstance') and cls == 'Ljava/lang/Class;': return Obj('Lacquire;')
            if s.same is not None and name == 'equals' and len(v) == 2 and v[0] is v[1]: return s.same                                                        # GR3 in 50 MP: our own rule of 116
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def lock(s, full, fix=1, gr3=0, raw=0, slot='', front=0):
            s.full, s.fix, s.same, s.slot, s.front, s.raw = full, fix, int(bool(full and gr3)), slot, front, {slot: raw}; s.wrote = {}; s.call('Lcom/RamPatcher;->NoiseModelLock()V', Obj('Lcom/RamPatcher;')); s.same = None
            return {k: s.wrote.get(k) for k in (A1, A2)}
    return K


if __name__ == '__main__':
    A, B = N.phone(sys.argv[1], sys.argv[4:]), N.phone(sys.argv[2], sys.argv[4:])
    for lens in '3459':
        for he in 0, 1:
            r = []
            for K in A, B: p = K(lens=lens); p.photo(he=he); x = p.photo(he=he); r.append((p.frames(x), [x[k] for k in ('order', 'frames', 'late', 'none', 'first', 'last', 'back')], troubles(p, x, 20 if he else 17)))
            ok('%s %s: photo as in 021' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0] == r[1] and not r[1][2], r[1][2] or '%d frames' % r[1][1][1])
    p = patcher(B, sys.argv[3])(lens='9'); p.photo(he=0); q = patcher(B, sys.argv[3])(lens='9'); q.photo(he=0); q.files.add('x9u_12mp022_off.txt')
    for slot in '', '_2', '_3', '_4':
        t = 'lens %-5s' % (slot or 'main'); ok('%s 50 MP GR1, ER, SR: frames of 16 bits, as before' % t, p.lock(1, slot=slot) == FIX); ok('%s 50 MP GR3: GCam\'s own bytes, as before' % t, p.lock(1, gr3=1, slot=slot) == STOCK)
        ok('%s 12 MP, RAW on Auto or RAW10: GCam\'s own bytes' % t, p.lock(0, slot=slot) == p.lock(0, slot=slot, raw=1) == p.lock(0, slot=slot, raw=0x25) == STOCK); ok('%s 12 MP, RAW16 chosen: 16 bits' % t, p.lock(0, slot=slot, raw=0x20) == FIX)
        ok('%s 12 MP, off file: as before' % t, q.lock(0, slot=slot) == FIX); ok('%s setting off: stays off' % t, p.lock(0, fix=0, slot=slot) == p.lock(1, fix=0, slot=slot) == STOCK)
    ok('12 MP, front camera: as set', p.lock(0, front=1) == FIX and p.lock(0, fix=0, front=1) == STOCK); ok('said in the log', any('X9U_022 12 MP' in l for l in p.lines))
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
