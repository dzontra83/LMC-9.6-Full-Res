"""Host check for X96_532 on the phone model of ../X96_531/verify531.py.
 1. Text: against 531 only X96Bright530.stretch and the start line differ.
 2. What 496 is told, every level of the brightest 0.1 % with six strengths of lamp light: nothing in the way, x96_lift532_off.txt (as in 531), x96_bright530_off.txt (as in 529), with the log lines.
 3. The highlight step as a whole with the levels of his photos of 1 Jan 2027, by day, held by the light step, and when something goes wrong.
python3 verify532.py SMALI5_531 SMALI5_532 SMALI2_526 SMALI4 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; SMALI2, SMALI4: classes2 and classes4 of 529; GCAM_SMALI: classes, classes3)"""
import difflib, re, struct, sys
from pathlib import Path
ME = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(ME.parent / 'X96_531')]
from verify531 import *
OFF2 = 'x96_lift532_off.txt'


def told(p, lamp, limit):                                                                         # what 496 is told; -1: nothing to do; limit None: 529
    if lamp <= 0 or limit is None: return p
    if p >= limit: return -1 if lamp >= 100 else p + (239 - p) * lamp // 100
    F = lambda x: struct.unpack('f', struct.pack('f', x))[0]; g = F((limit - p) / (p - 152)) if p > 152 else 9                # the phone's numbers have 24 bits; at 192 it is a tie
    return p if g >= F(.35) else p + (max(p, min(239, int(F(F(F(F(152 * g) + 245) / F(1 + g)) + .5)))) - p) * lamp // 100


if __name__ == '__main__':
    d5 = sys.argv[1:3]; gc = [sys.argv[3]] + sys.argv[5:] + [sys.argv[4]]; A, B = (strict(story(d, gc), d) for d in d5)
    # ---- 1. text: labels are numbered anew when a method is written, so they are taken out
    read = lambda d: {str(p.relative_to(d)): p.read_text() for p in Path(d).rglob('*.smali')}; a, b = map(read, d5); ch = sorted(k for k in a if a[k] != b[k])
    ok('classes5: only X96Bright530 and acquire differ from 531', set(a) == set(b) and ch == ['X96Bright530.smali', 'acquire.smali'], ch)
    def methods(s): return {m[1]: [re.sub(r':\w+', ':', l.strip()) for l in m[2].split('\n') if l.strip()] for m in re.finditer(r'^\.method ([^\n]*)\n(.*?)^\.end method', s, re.M | re.S)}
    for k, w in (('X96Bright530.smali', ['static stretch(I)I']), ('acquire.smali', None)):
        x, y = methods(a[k]), methods(b[k]); q = [m for m in x if x[m] != y.get(m)]; d = [l for m in q for l in difflib.unified_diff(x[m], y[m], n=0, lineterm='') if l[:1] in '+-' and l[:3] not in ('+++', '---')]
        if w: ok('X96Bright530: only stretch; put in: %s' % [l[1:] for l in d if l[0] == '+' and 'const-string v4' not in l], set(x) == set(y) and q == w and sum(l[0] == '-' for l in d) == 2 and sum(l[0] == '+' for l in d) == 10, d)
        else: ok('acquire: only the start line', set(x) == set(y) and len(q) == 1 and len(d) == 2 and d[1][1:].replace('X96_532 rooms under lamps: bright highlights are not lifted (off: x96_lift532_off.txt); ', '') == d[0][1:], q)
    # ---- 2. what 496 is told
    for n, K, files, limit in (('532', B, (), 200), ('x96_lift532_off.txt', B, (OFF2,), 215), ('x96_bright530_off.txt', B, (OFF,), None), ('both files', B, (OFF, OFF2), None), ('531', A, (), 215)):
        o = K(lens='5', mode='3', files=files); g = []
        for lamp in (0, 1, 40, 78, 99, 100):
            for p in range(152, 240):
                o.static[C_ + '->lamp:I'] = lamp; o.lines.clear(); r = o.call(N_ + '->stretch(I)I', p); w = told(p, lamp, limit); L = [i for i in o.lines if 'a room under lamps' in i]; say = lamp > 0 and limit and (p >= limit or p > 152 and (limit - p) / (p - 152) < .35)
                if r != w or o.crash or len(L) != bool(say) or say and not (('not lifted' in L[0]) == (w < 0) and '%d of 255' % p in L[0] and ('X96_532' in L[0]) == (K is B)): g.append((lamp, p, r, w, o.lines))
        ok('%-22s every level, six strengths of lamp light' % n, not g, g[:3])
    top = [(p, lift(p, p), lift(told(p, 100, 215), p) if told(p, 100, 215) > 0 else p, lift(told(p, 100, 200), p) if told(p, 100, 200) > 0 else p) for p in range(176, 240)]
    ok('   level of the brightest 0.1 %%, under lamps, 529 / 531 / 532: %s' % ' '.join('%d:%.0f/%.0f/%.0f' % t for t in top[::4]), all(w <= y + 1e-6 and w >= p for p, x, y, w in top) and all(w < p + .51 for p, x, y, w in top if p >= 200) and all(v[3] >= u[3] - 4.5 for u, v in zip(top, top[1:])), top)
    # ---- 3. the whole step
    def step(K):
        class S_(K):
            level, held_, broken = 215, 0, 0
            def invoke(s, kind, cls, sig, name, params, ret, v):
                if cls == 'LTemporalBinning$N;' and name == 'y': s.got.append(('old', v[-1])); return 0
                if cls == 'LTemporalBinning$N;' and name == 'h': return s.level * 1000
                if cls == 'LX96Soft496;' and name == 'top': s.got.append(('top', v[-1])); return 230
                if cls == 'LX96Soft496;' and name == 'on': return 1
                if cls == 'LX96Light521;' and name == 'held': return s.held_
                if name == 'tell' and cls in ('LX96Light521;', 'LX96Learn524;', 'LX96Res525;', 'LX96Near526;', 'LX96Calm528;'): return None
                if s.broken and name == 'flag154' and v[-1] == OFF2: raise JThrow('Ljava/lang/IllegalStateException;', 'a test')
                return super().invoke(kind, cls, sig, name, params, ret, v)
        return S_
    def finish(K, level, lamp, held=0, files=(), broken=0): p = step(K)(lens='5', mode='3', files=files); p.got = []; p.level, p.held_, p.broken = level, held, broken; p.static[C_ + '->lamp:I'] = lamp; p.lines.clear(); p.call('LX96Soft496;->y(JIIIIIII)I', 0x1000, 8160, 6144, 3, 24480, 1, 0, 0); return p.got, p.crash, [l for l in p.lines if 'X96_49' in l or 'X96_53' in l]
    for n, k, w in (('08:43:21, TV off, 204', (204, 100), []), ('the same, x96_lift532_off.txt', (204, 100, 0, (OFF2,)), [229]), ('08:43:46, x96_bright530_off.txt, 204', (204, 100, 0, (OFF,)), [204]), ('08:39:42, TV darker, 202', (202, 100), []), ('08:39:16, TV bright, 180', (180, 100), [180]), ('196', (196, 100), [told(196, 100, 200)]), ('by day, 204', (204, 0), [204]),
                     ('200', (200, 100), []), ('weak lamp light, 204', (204, 40), [218]), ('held by the light step', (180, 100, 1), []), ('an error inside: as in 529, a line in the log', (204, 100, 0, (), 1), [204])):
        g = finish(B, *k); t = [v for m, v in g[0] if m == 'top']; old = [v for m, v in g[0] if m == 'old']
        ok('%-46s %s' % (n, 'lifted, soft end above %d' % t[0] if t else 'not lifted'), t == w and not g[1] and len(old) == 1 and old[0] & 0x200 and ('error' not in n or any('X96_530 photo as in 529' in l for l in g[2])), g)
    ok('by day and off: the same calls as in 531', all(finish(A, p, l, 0, f)[0] == finish(B, p, l, 0, f)[0] for p in range(176, 240, 3) for l, f in ((0, ()), (100, (OFF,)))), None)
    print('all right' if not W.V.bad else '%d WRONG' % W.V.bad); sys.exit(W.V.bad)
