"""Host check for X96_501. python3 -B verify501.py XENIUS_X96_500_UNSIGNED.apk XENIUS_X96_501_UNSIGNED.apk apktool.jar        (needs a JDK, numpy, unicorn)
 1. The package: classes5.dex differs, libx96sky501.so is new at the end, everything else is the same, in the same place.
 2. All code of classes5 is that of 500, letter by letter, except: start line, one call in acquire.rg, X96Glow497 (tells the light), one call in X96Saved495 (log); X96Sky501 and X96Report501 are new.
 3. acquire.rg from both finished APKs runs in ../X96_467/smalivm.py with the real ARM libraries (unicorn), 12 and 50 MP, four lenses: the new step is the last one, everything before it is as in 500: calls, numbers, picture;
    off file, library missing, no thread, a late one, interrupted, unknown picture.
 4. When it runs: light at the press, daylight, DCG, 200 mm, an old press."""
import os, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(R / 'X96_501/test')]; ARGV = sys.argv[:]
t = (R / 'X96_497/verify497.py').read_text(); a, b, c = t.index('import os, re'), t.index('\n# 1\n'), t.index('\n# 3\n'); d = t.index('\nL = [{k: so(i, k)', c); head, model = t[a:b], t[c:d]
def put(s, old, new, n=1): assert s.count(old) == n, (old, s.count(old)); return s.replace(old, new)
exec(compile(put(head, "R = Path(__file__).resolve().parent.parent; ", "R = Path(%r); " % str(R)), 'verify497 head', 'exec'))
SKY = 'lib/arm64-v8a/libx96sky501.so'
model = put(model, r"r'LX96(Soft496|Uw497|Glow497);-><clinit>'", r"r'LX96(Soft496|Uw497|Glow497|Sky501);-><clinit>'")
model = put(model, "('LTemporalBinning$N;', 'LX96Soft496;', 'LX96Uw497;', 'LX96Glow497;')", "('LTemporalBinning$N;', 'LX96Soft496;', 'LX96Uw497;', 'LX96Glow497;', 'LX96Sky501;')")
model = put(model, "if not s.lib and '497' in c: raise", "if not s.lib and '501' in c: raise"); model = put(model, "s.libs[SOFT if '496' in c else FIN]", "s.libs[SOFT if '496' in c else SKY if '501' in c else FIN]")
model = put(model, "v[0] == 'x96fin497'", "v[0] == 'x96sky501'"); model = put(model, "cls == 'LX96Uw497;' and name in ('start', 'join') and 'static' not in kind", "cls in ('LX96Uw497;', 'LX96Sky501;') and name in ('start', 'join') and 'static' not in kind")
model = put(model, "s.call('LX96Uw497;->run()V', v[0].f['run'])", "s.call(v[0].f['run'].cls + '->run()V', v[0].f['run'])", 2)
exec(compile(model, 'verify497 model', 'exec'))

# 1
x, y = ([(i.filename, i.CRC, i.file_size, i.compress_type) for i in z.infolist()] for z in Z); ch = [q[0] for p, q in zip(x, y) if p != q]
ok('package: %d entries and one new, changed: %s' % (len(x), ', '.join(ch)), [p[0] for p in x] == [q[0] for q in y[:-1]] and y[-1][0] == SKY and ch == ['classes5.dex']); ok('every entry reads back', Z[1].testzip() is None)
raw = open(APK[1], 'rb'); al = []
for i in Z[1].infolist():
    raw.seek(i.header_offset + 26); n, e = (int.from_bytes(raw.read(2), 'little') for _ in 'ab'); o = i.header_offset + 30 + n + e
    if i.compress_type == 0 and o % (4096 if i.filename.endswith('.so') else 4): al.append(i.filename)
ok('alignment of stored entries', not al); ok('no signature files', not [q[0] for q in y if re.match(r'META-INF/.*\.(RSA|DSA|EC|SF|MF)$', q[0])])

# 2
a, b = S; names = lambda d: {p.name for p in d.glob('*.smali')}; ok('classes: two new', names(b) - names(a) == {'X96Sky501.smali', 'X96Report501.smali'} and not names(a) - names(b)); df = sorted(n for n in names(a) if lines(a / n) != lines(b / n)); ok('classes that differ: ' + ', '.join(df), df == ['X96Glow497.smali', 'X96Saved495.smali', 'acquire.smali']); sv = [lines(d / 'X96Saved495.smali') for d in (a, b)]; ok('X96Saved495: only the one call for the log', [x for x in sv[1] if x != 'invoke-static/range {p1 .. p1}, LX96Report501;->say(Ljava/lang/String;)V'] == sv[0] and len(sv[1]) == len(sv[0]) + 1)
p, q = methods(a / 'acquire.smali'), methods(b / 'acquire.smali'); m = sorted(k.split('(')[0] for k in p if p[k] != q.get(k)); ok('methods of acquire that differ: ' + ', '.join(m), m == ['rg', 'run'] and set(p) == set(q))
f = lambda t: [re.sub(r':(\w+?)_[0-9a-f]+', r':\1', l.strip()) for l in t.split('\n') if l.strip()]; o, n = ([f(v) for h, v in d.items() if h.startswith('rg(')][0] for d in (p, q)); NEW = 'invoke-static/range {v3 .. v10}, LX96Sky501;->go(JIIIIII)V'; ok('rg: only the one call', n.count(NEW) == 1 and [x for x in n if x != NEW] == o)
g = [methods(d / 'X96Glow497.smali') for d in (a, b)]; ok('X96Glow497: only go, and lit is new', set(g[1]) - set(g[0]) == {'lit()J'} and [k for k in g[0] if g[0][k] != g[1][k]] == ['go(JIIIIIII)V'.replace('IIIIIII', 'IIIIII')])

# 3
HOST = __import__('native501').Host(); L = [{k: so(i, k) for k in (TBIN, SOFT, FIN)} for i in (0, 1)]; L[1][SKY] = so(1, SKY); rng = np.random.default_rng(3); H = 1024; full = {}
import native501
for w in (4096, 8192):
    _, _, _, k = native501.sky(H, w, .6); x0 = w // 2 - 200; e = np.exp(-((np.mgrid[0:400, 0:400] - 200) ** 2).sum(0) / 90 ** 2)[..., None]; k[300:700, x0:x0 + 400] = np.clip(e * np.array([300, 262, 190]) + (1 - e) * k[300:700, x0:x0 + 400], 0, 255).astype(np.uint8); full[w] = k      # a night sky with a lamp in it
OWN = [('X96Sky501.start', None), ('X96Sky501.step', (0, 1)), ('X96Sky501.step', (0, 0)), ('X96Sky501.step', (1, 0)), ('X96Sky501.step', (2, 1)), ('X96Sky501.step', (2, 0))]
def steps(v): return [(n, x if n.endswith('step') else None) for n, x in v.said if n.startswith('X96Sky501')]
def before(v): return [x for x in v.said if 'Sky501' not in x[0] and x != ('load', ('x96sky501',)) and x[0] != 'interrupted']
def heads(v): return [l for l in v.log if 'X96_501' in l]
for w, name in ((4096, '12 MP'), (8192, '50 MP')):
    k = full[w]
    for lens in '3459':
        u, v = Pic(S[0], L[0], lens), Pic(S[1], L[1], lens); o, n = u.run(k), v.run(k); i = [j for j, x in enumerate(v.said) if x[0].startswith('X96Sky501')]; cut = v.said[:i[0] - 1] if i else []
        ok('%s, lens %s: everything before it as in 500, then the new step, nothing after it' % (name, lens), [x for x in before(v) if x[0] != 'thread'] == [x for x in u.said if x[0] != 'thread'] and cut == u.said and steps(v) == OWN and v.said[-1][0].startswith('X96Sky501') and [l for l in v.log if 'X96_501' not in l] == u.log and len(heads(v)) == 1, ' '.join(heads(v)))
        d = n.astype(int) - o; lum = o.astype(float) @ [.299, .587, .114]; c = 16 if w > 4096 else 8; big = np.pad(lum.reshape(H // c, c, w // c, c).mean((1, 3)) > 100.5, 1); big = np.min([np.roll(big, (y_, x_), (0, 1)) for y_ in (-1, 0, 1) for x_ in (-1, 0, 1)], 0)[1:-1, 1:-1]; far = np.kron(big, np.ones((c, c))) > 0; assert far.sum() > 5000; ok('    the picture is what the library makes of that of 500, brightness as it was, the lamp untouched', (native501.go(HOST, o)[0].astype(int) - n != 0).mean() < 2e-4 and (d != 0).mean() > .3 and abs((d @ [.299, .587, .114]).mean()) < .02 and not d[far].any())
    u = Pic(S[0], L[0], '5'); o = u.run(k); v = Pic(S[1], L[1], '5'); n = v.run(k); same = []
    for th in (0, 2, 3): x = Pic(S[1], L[1], '5', thread=th); same.append((x.run(k) == n).all() and sorted(steps(x), key=str) == sorted(OWN, key=str)); same.append((x.names().count('interrupted') == 2) == (th == 3))
    ok('%s: no thread to be had, a late thread, interrupted while waiting: the same picture' % name, all(same), str(same) if not all(same) else ''); v = Pic(S[1], L[1], '5', files=('x96_sky501_off.txt',)); q = v.run(k); ok('%s, off file: picture, calls and numbers of 500, no line of 501' % name, (q == o).all() and v.said == u.said and v.log == u.log)
    v = Pic(S[1], L[1], '5', lib=False); q = v.run(k); e = v.log[:], before(v); v.run(k); ok('%s, library missing: picture and calls of 500, one line in the log, once' % name, (q == o).all() and e[1] == u.said and sum('X96_501' in x for x in e[0]) == 1 and not heads(v), [x for x in e[0] if 'X96_501' in x][0])
b_ = full[4096][:200]; u, v = Pic(S[0], L[0], '5'), Pic(S[1], L[1], '5'); q, r = v.run(b_), u.run(b_); ok('a picture the library does not know: as in 500', (q == r).all() and [x[0] for x in steps(v)] == ['X96Sky501.start'], ' '.join(heads(v)))
b_ = np.full((512, 4096, 3), 180, np.uint8); v = Pic(S[1], L[1], '5'); q = v.run(b_); ok('nothing dark in it: only looked at', [x for x in steps(v)] == OWN[:4], ' '.join(heads(v)))

# 4
k = full[4096][:512, 1500:2600].copy(); PR = 'LX96Glow497;->press()V'
def shot(at_press, later, lens='3', wait=5000, **z):
    v = Pic(S[1], L[1], lens, light=at_press, **z); v.pic = None; v.call(PR); v.now += wait; v.p['X96VET'], v.p['X96VISO'] = smalivm.Box('Long', later[0]), smalivm.Box('Integer', later[1]); q = v.run(k); u = Pic(S[0], L[0], lens, light=at_press, **z); u.pic = None; u.call(PR); u.now += wait; u.p.update({'X96VET': v.p['X96VET'], 'X96VISO': v.p['X96VISO']}); o = u.run(k)
    return any('step' in n for n in v.names()), ('X96Glow497.warm' in v.names()) == ('X96Glow497.warm' in u.names()), (q == o).all(), v.log
DAY, EVE = (1900000, 50), (10000000, 277); D8 = (1900000, 400), (10000000, 2216)
for n, g, want in (('evening', shot(EVE, EVE), 1), ('daylight', shot(DAY, DAY), 0), ('evening, phone turned to a window afterwards', shot(EVE, DAY), 1), ('daylight, phone put on the table afterwards', shot(DAY, EVE), 0), ('pressed more than two minutes ago: the light now counts', shot(DAY, EVE, wait=130000), 1), ('DCG by day (ISO told eight times too high)', shot(D8[0], D8[0], dcg='3', full=False), 0),
                  ('DCG in the evening', shot(D8[1], D8[1], dcg='3', full=False), 1), ('DCG 200 mm, ISO is right there', shot(EVE, EVE, '9', dcg='9', full=False), 1), ('12 MP without DCG', shot(EVE, EVE, full=False), 1)):
    ok('4 %s: %s' % (n, 'runs' if want else 'does not run, picture of 500 to the last digit'), g[0] == bool(want) and g[1] and g[2] != bool(want), ' '.join(l for l in g[3] if 'X96_501' in l) if not want else '')
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
