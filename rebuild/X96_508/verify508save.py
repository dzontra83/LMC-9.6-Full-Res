#!/usr/bin/env python3
"""python3 verify508save.py CLASSES2_507 CLASSES2_508 CLASSES5_508 photo.jpg ...: a very large JPEG is saved with only its head going through GCam's copies (X96Big508.cut and write). GCam's own code (puq.aY, puf, pga, pfu, pfz, pfj) runs here
on the bytes of real photos with their HDR part, shortened to 60000 bytes, and the limit of 40 MB lowered: the file must be the same as from 507, byte for byte"""
import re, shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / 'X96_467')]
from smalivm import VM, Obj, Arr, JThrow
NEED = 'puq puf pub pue pud pua pga pfu pfz pfj pfy pfl rsu rss rrf'.split()
XMP = b'http://ns.adobe.com/xap/1.0/\0<x:xmpmeta new head from GCam/>' + b'x' * 700


class V(VM):
    out = None; most = 0
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'Lpuf;' and name == 'l': return s.arr('B', [x - 256 if x > 127 else x for x in XMP])          # the new XMP, which GCam makes out of the old one and the photo's own
        if cls == 'Lpuf;' and name in ('c', 'd'): return Obj('Lrss;') if name == 'c' else Obj('Lrsu;', a=Obj('Lexq;'), b=None)
        if cls == 'Lrss;' and name == 'f': return Obj('Lexq;')
        if cls == 'Lrrf;' or 'android/util/Log' in cls: return None
        if name == 'm' and cls.endswith('/ExifInterface;'):
            q = Obj('Lpfj;', a=s.arr('B', [0]), b=0, c=0); f = Obj('Lpfu;'); s.call('Lpfu;-><init>(Ljava/io/OutputStream;Lcom/google/android/libraries/camera/exif/ExifInterface;Lpfl;)V', f, v[1], v[0], None); g = Obj('Lpga;'); s.call('Lpga;-><init>(Lpfz;)V', g, f); return g
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def iget(s, o, ref): return '' if ref.endswith('->bA:Ljava/lang/String;') else super().iget(o, ref)
    def api(s, cls, name, params, ret, v, sig):
        c = cls.strip('L;'); k = c.split('/')[-1] + '.' + name
        if c == 'java/lang/String' and name == '<init>': v[0].f['str'] = bytes(x & 255 for x in v[1].a).decode('latin-1'); return
        if name == 'equals' and isinstance(v[0], Obj) and 'str' in v[0].f: return int(v[0].f['str'] == v[1])
        if c == 'java/util/ArrayList' and name == 'add' and len(v) == 3: v[0].f['d'].insert(v[1], v[2]); return
        if c == 'java/util/List' and name in ('add', 'set') and len(v) == 3: d = v[0].f['d']; o = d[v[1]] if name == 'set' else None; d[v[1]:v[1] + (name == 'set')] = [v[2]]; return o
        return super().api(cls, name, params, ret, v, sig)
    def android(s, c, name, params, ret, v, sig):
        k = c.split('/')[-1] + '.' + name; o = v[0] if v else None
        if k == 'psf.e': return Obj('Ljava/io/FileOutputStream;', b=s.out)
        if k == 'ByteArrayOutputStream.<init>': o.f['b'] = bytearray(); return
        if k == 'ByteArrayOutputStream.toByteArray': return s.arr('B', [x - 256 if x > 127 else x for x in o.f['b']])
        if name == 'write' and isinstance(o, Obj) and 'b' in o.f:
            if params == ['I']: o.f['b'].append(v[1] & 255)
            else: a = v[1].a; i, n = (v[2], v[3]) if len(v) > 2 else (0, len(a)); assert 0 <= i <= i + n <= len(a); o.f['b'] += bytes(x & 255 for x in a[i:i + n])
            return
        if name in ('close', 'flush', '<init>') and ('Stream' in c or 'Exception' in c): return
        if k == 'System.arraycopy': a, i, b, j, n = v; assert i + n <= len(a.a) and j + n <= len(b.a) and i >= 0 and j >= 0; b.a[j:j + n] = a.a[i:i + n]; return
        if k == 'Arrays.copyOf': return s.arr(v[0].t, v[0].a[:v[1]])
        if k in ('Math.min', 'Math.max'): return min(v) if name == 'min' else max(v)
        if k == 'ThreadLocal.get': return o.f.get('x')
        if k == 'ThreadLocal.set': o.f['x'] = v[1]; return
        if k == 'ThreadLocal.remove': o.f.pop('x', None); return
        if k == 'String.getBytes': return s.arr('B', [x - 256 if x > 127 else x for x in v[0].encode()])
        if k == 'acquire.log' or name in ('L', 'log', 'dbgLog'): print('     ', v[-1]); return
        raise NotImplementedError(k + sig)


def machine(classes2, classes5=None):
    with tempfile.TemporaryDirectory() as d:
        for n in NEED: shutil.copy(Path(classes2) / (n + '.smali'), d)
        if classes5:
            t = re.sub(r'\n *\.annotation.*?\n *\.end annotation\n', '\n', (Path(classes5) / 'X96Big508.smali').read_text(), flags=re.S); assert t.count('0x2625a00') == 1; (Path(d) / 'X96Big508.smali').write_text(t.replace('0x2625a00', '0x7530'))         # 40 MB: 30000 bytes here
        return V(d)


def save(m, jpeg, new, tail=b''):
    b = m.arr('B', [x - 256 if x > 127 else x for x in jpeg]); m.out = bytearray(); exif = Obj('Lcom/google/android/libraries/camera/exif/ExifInterface;'); big = 0
    if new:
        t = next(k for k in m.static if k.startswith('LX96Big508;->') and k.endswith('Ljava/lang/ThreadLocal;')); m.static[t] = m.static[t] or Obj('Ljava/lang/ThreadLocal;')
        c = m.call('LX96Big508;->cut([BLjava/lang/Object;)[B', b, exif); big = len(c.a); b = c
    if tail: b = m.arr('B', b.a + list(tail))
    m.call('Lpuq;->aY([BLcom/google/android/libraries/camera/exif/ExifInterface;Lpsf;)J', b, exif, Obj('Lpsf;')); return bytes(m.out), big


if __name__ == '__main__':
    a, b, bad = machine(sys.argv[1]), machine(sys.argv[2], sys.argv[3]), 0; b.invoke_ = b.invoke
    def quiet(kind, cls, sig, name, params, ret, v): return None if cls == 'LX96Big508;' and name in ('say', 'once') else b.invoke_(kind, cls, sig, name, params, ret, v)
    b.invoke = quiet
    for f in sys.argv[4:]:
        j = Path(f).read_bytes(); e = j.rfind(b'\xff\xd8\xff'); s = j.index(b'\xff\xda'); p = 2
        while j[p + 1] != 0xda: p += 2 + (j[p + 2] << 8 | j[p + 3])
        full = j[:p + 25000] + j[max(e, p + 25000):][:35000] if e > p + 25000 else j[:p + 60000]           # head, some picture, and the start of the HDR part behind it
        for name, x, t in ('photo', full, b''), ('small photo', full[:p + 25000 - max(0, p + 25000 - 29000)], b''), ('with something behind it', full, bytes(range(100))):
            u, _ = save(a, x, 0, t); w, n = save(b, x, 1, t); ok = u == w and u != x and len(u) > 1000 and (n == len(x) if name == 'small photo' else n == p + 4096 and u.endswith((x + t)[-1000:])); bad += not ok
            print('ok   ' if ok else 'WRONG', Path(f).name.split('-')[-1][:30], name, len(x), 'bytes, head', p, '-> through GCam', n, '-> file', len(w), 'the same as in 507' if u == w else 'differs')
    print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
