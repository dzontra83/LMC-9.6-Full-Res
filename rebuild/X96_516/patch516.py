"""X96_516 on 515's classes2 and classes5, with tools/dex/pysmali.py (no apktool, no JDK).
back(D2, D5)      200 MP out: the repository's own patches 508 to 513 backwards, last step first; their classes go. classes2 is then that of 507 again, byte for byte
patch5(D5)        ER out of the menu, its place goes to GR1 (X96Mode516); blurred GR1 frames in little light: switch and log (X96Sharp490)
patch_lib         libx96cfa187.so: native/ae516.c in place of ae505.c"""
import importlib.util, re, struct, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
import patch016
from patch016 import lines
from pysmali import methods
Forward = patch016.Smali
GONE = ('LX96Big508', 'LX96Big511', 'LX96Cell513'); LIBS = ('lib/arm64-v8a/libx96big511.so', 'lib/arm64-v8a/libx96cell513.so'); LIB = 'lib/arm64-v8a/libx96cfa187.so'
TOUCHED = ('acquire', 'X96Hold', 'X96Mem489', 'X96Meta153', 'X96Pro471', 'X96Saved495', 'X96View498'); TOUCHED2 = ('lwo', 'pox', 'puq'); LOCALS = {('X96Pro471', 'j'): 1}


class Back(Forward):
    """takes the steps of a patch and does the opposite of each"""
    def __init__(s, p): s.p, s.t, s.steps = p, p.read_text(), []
    def swap(s, m, old, new, count=1):
        if (s.p.stem, m) != ('acquire', 'equals'): s.steps.append((s.undo, m, lines(old), lines(new), count))          # equals: 508 put it in, 509 took it out
    def start(s, m, add): s.steps.append((s.undo, m, [], lines(add), 1))
    def locals(s, m, n): s.steps.append((Forward.locals, s, m, LOCALS[s.p.stem, m]))
    def sub(s, old, new, within=None): s.steps.append((Forward.sub, s, new, old, within))
    def undo(s, m, old, new, count):
        """labels are numbered anew in every build, so each stands for whatever is there; those the patch brought along (:x5..) are found with it and go"""
        label = lambda l: l if l.startswith('const-string') else re.sub(r'(?<![\w;/]):([a-z_]+\w*)(?=$|[\s},])', r'<L\1>', re.sub(r'\\g<(\w+)>', r'<\1>', l)); used = set()
        def word(x): n = x.group(1); r = '(?P=%s)' % n if n in used else r'(?P<%s>:?[\w:/$-]+)' % n; used.add(n); return r
        pat = ''.join(r'[ ]*' + re.sub(r'\\?<(\w+)\\?>', word, re.escape(label(l))) + r'\n+' for l in new); rep = ''.join('    ' + re.sub(r'<(\w+)>', r'\\g<\1>', label(l).replace('\\', '\\\\')) + '\n\n' for l in old)
        a, b = s.span(m); part, k = re.subn(pat, rep, s.t[a:b]); assert k == count, (s.p.stem, m, k, new[:3]); s.t = s.t[:a] + part + s.t[b:]
    def save(s):
        for f, *a in reversed(s.steps): f(*a)
        for m, _, body in methods(s.t):                                                                    # labels nobody jumps to any more
            t = body
            for l in set(re.findall(r'^    :(\w+)$', body, re.M)):
                if len(re.findall(r':%s\b' % l, body)) == 1: t = re.sub(r'^    :%s\n+' % l, '', t, flags=re.M)
            s.t = s.t.replace(body, t)
        s.p.write_text(s.t)


def undo(v, what, d):
    """patch5 or patch2 of build v backwards on the classes in d; its lines that bring classes along are left out"""
    p = R / ('X96_%d/patch%d.py' % (v, v)); src = p.read_text(); body = src[src.index('def %s(d):' % what):].split('\n\n\n')[0].split('\n')
    body = ['    d = Path(d)' if 'glob(' in l else l for l in body if not l.strip().startswith(('for p in old:', 'for p in s:'))]; ns = {'__file__': str(p), '__name__': 'x'}
    exec(src, ns); ns['Smali'] = Back; exec('\n'.join(body), ns); ns[what](d)


def back(D2, D5):
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        for D, names in (D2, TOUCHED2), (D5, TOUCHED): [(t / (c + '.smali')).write_text(D.text('L%s;' % c)) for c in names]
        for v in range(513, 507, -1): undo(v, 'patch5', t)
        undo(508, 'patch2', t); ch = {}
        for D, names in (D2, TOUCHED2), (D5, TOUCHED):
            for c in names: ch[c] = D.take('L%s;' % c, (t / (c + '.smali')).read_text())
    for c in [k.type for k in D5.K if k.type.split('$')[0].rstrip(';') in GONE]: D5.drop(c)
    return ch


OLD = 'X96_515 outdoors at dusk told by focus and colour'
NEW = 'X96_516 200 MP and ER are gone; GR1 leaves blurred frames out in little light too (off: x96_dimblur516_off.txt); ' + OLD
def patch5(D):
    ch = {}; n = 0
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); names = [k.type[1:-1] for k in D.K if '"quick_save"' in D.text(k.type)]; assert sorted(names) == ['X96Dark483', 'X96Fine507', 'X96Merge478', 'acquire'], names
        for c in names + ['X96Sharp490']: (t / (c + '.smali')).write_text(D.text('L%s;' % c))
        for c in names:                                                                                     # every question for the mode
            a = Smali(t / (c + '.smali')); a.t, k = re.subn(r'(const-string (\w+), "quick_save"\n+\s*invoke-static \{\2\}, )Lmod/Fix/Pref;->MenuValue\(', r'\1LX96Mode516;->get(', a.t); n += k; a.save()
        assert n == 39, n
        a = Smali(t / 'acquire.smali'); a.sub(OLD, NEW)
        # ---- the menu: three modes; the place in the list is one less than the number of the mode
        a.swap('mode217', 'const/4 v2, 0x4\nnew-array v3, v2, [Ljava/lang/CharSequence;\nconst/4 v4, 0x0\nconst-string v5, "ER (Ed remosaic, merge 1)"\naput-object v5, v3, v4\nconst/4 v4, 0x1\nconst-string v5, "SR (vivo remosaic, merge 1)"\naput-object v5, v3, v4\n'
               'const/4 v4, 0x2\nconst-string v5, "GR3 (quad RAW, merge 3)"\naput-object v5, v3, v4\nconst/4 v4, 0x3\nconst-string v5, "GR1 (quad RAW, Sabre merge 1)"\naput-object v5, v3, v4',
               'const/4 v2, 0x3\nnew-array v3, v2, [Ljava/lang/CharSequence;\nconst/4 v4, 0x0\nconst-string v5, "SR (vivo remosaic, merge 1)"\naput-object v5, v3, v4\n'
               'const/4 v4, 0x1\nconst-string v5, "GR3 (quad RAW, merge 3)"\naput-object v5, v3, v4\nconst/4 v4, 0x2\nconst-string v5, "GR1 (quad RAW, Sabre merge 1)"\naput-object v5, v3, v4')
        a.swap('mode217', 'if-ltz v4, <a>\nconst/4 v5, 0x3\nif-le v4, v5, <b>\n<a>\nconst/4 v4, 0x0\n<b>', 'add-int/lit8 v4, v4, -0x1')
        a.swap('onClick', 'const/4 v0, 0x3\nif-gt p2, v0, <x>\nconst-string v0, "quick_save"', 'const/4 v0, 0x2\nif-gt p2, v0, \\g<x>\nadd-int/lit8 p2, p2, 0x1\nconst-string v0, "quick_save"')
        a.sub(' (0 ER, 1 SR, 2 GR3, 3 GR1), camera restart', ' (1 SR, 2 GR3, 3 GR1), camera restart')
        # ---- the tile, the name of the file
        a.swap('toString', 'if-eqz v0, <x>\nconst/4 v1, 0x1', 'const/4 v1, 0x1'); a.swap('toString', 'const-string v0, "SR"\nreturn-object v0\n<x>\nconst-string v0, "ER"\nreturn-object v0', 'const-string v0, "SR"\nreturn-object v0')
        a.swap('tg', 'const-string v3, "\\\'_9.6-ER\\\'"\nif-eqz v2, <x>\nconst/4 v4, 0x1', 'const/4 v4, 0x1'); a.save()
        # ---- blurred frames of GR1
        a = Smali(t / 'X96Sharp490.smali'); set_ = 'invoke-static {v0, v5, v6, p0}, LX96Cfa187;->d(IJI)I'; a.swap('shot', set_, set_ + '\ninvoke-static {}, LX96Sharp490;->dim()V')
        end = 'invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;\nmove-result-object v1\ninvoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V'; a.swap('tell', end, 'invoke-static {v6}, LX96Sharp490;->more(Ljava/lang/StringBuilder;)V\n' + end)
        a.t = a.t.rstrip('\n') + '\n\n' + (HERE / 'smali/X96Sharp490.add.smali').read_text(); a.save()
        for c in names + ['X96Sharp490']: ch[c] = D.take('L%s;' % c, (t / (c + '.smali')).read_text())
    D.new((HERE / 'smali/X96Mode516.smali').read_text()); return ch


Smali = Forward
AT, OFF, WAS = 0x269900, 0x29900, 3280                                                                     # where the code is, the same in the file; so long is that of 505
def patch_lib(b, code, at, size):
    """as in patch505.py"""
    b = bytearray(b); u = lambda f, o: struct.unpack_from(f, b, o); ph, sh = u('<QQ', 32); n, = u('<H', 56); m, = u('<H', 60); assert sh == OFF + WAS and AT <= at < AT + len(code) and m == 21 and len(b) == sh + 64 * m
    seg = {u('<IIQ', ph + 56 * k): ph + 56 * k for k in range(n)}; last = seg[1, 5, 0x28000]; assert u('<QQQQ', last + 16) == (0x268000, 0x268000, sh - 0x28000, sh - 0x28000)
    code += bytes(-len(code) % 8); table = bytearray(b[sh:]); out = b[:OFF] + code; assert len(out) - 0x28000 < 0x4000
    struct.pack_into('<QQ', out, last + 32, len(out) - 0x28000, len(out) - 0x28000); struct.pack_into('<Q', out, 40, len(out))
    s = 64 * 20; assert struct.unpack_from('<QQQ', table, s + 16) == (AT, OFF, WAS); struct.pack_into('<Q', table, s + 32, len(code))
    dyn, st = 0x28ea0, 0x290e0; e, = [dyn + 24 * k for k in range(24) if out[st + struct.unpack_from('<I', out, dyn + 24 * k)[0]:].startswith(b'Java_X96Cfa187_d\0')]; i, a, z = struct.unpack_from('<HQQ', out, e + 6); assert i == 20 and AT <= a < AT + WAS
    struct.pack_into('<QQ', out, e + 8, at, size); return bytes(out + table)
