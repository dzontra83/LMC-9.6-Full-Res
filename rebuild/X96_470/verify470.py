"""Host check for X96_470: the checks of 469 with the new default, and photo by photo against the built 469.
Usage: python3 verify470.py smali_470 smali_469 smali_468 smali_467         (java Asm d classes5.dex dir, see X96_467)
shots.txt: his six photos on 469; the 272 older ones are in ../X96_469/shots.txt"""
import contextlib, io, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; P469 = HERE.parent / 'X96_469'; sys.dont_write_bytecode = True
D470, D469, D468, D467 = sys.argv[1:5]; HALF, MORE = 'x96_light470_off.txt', 'x96_light469_more.txt'; SRC = (P469 / 'verify469.py').read_text(); bad = 0
def check(what, got, want=True):
    global bad
    ok = got == want; bad += not ok; print((' ok   ' if ok else 'WRONG ') + what + ('' if ok else ': got %r, expected %r' % (got, want)))
def load(d, src, name):
    g = {'__file__': str(P469 / 'verify469.py'), '__name__': name}; a, sys.argv = sys.argv, ['', d, D468, D467]
    try: exec(compile(src, 'verify469.py', 'exec'), g)
    finally: sys.argv = a
    return g
CUT = SRC.split('\n# ----')[0]; assert "print('---" not in CUT
RULES = SRC.split('# ---------------------------------------------------------------- random viewfinders and plans, the decision alone\n')[1].split("st, wrong = Counter(), []\nfor cam in '3', '4', '5':\n    for files in")[0]
new, old = load(D470, CUT + '\n' + RULES, 'v470'), load(D469, CUT + '\n' + RULES, 'v469'); N, O = new['N'], old['N']; one, ms, tet, OFF = new['one'], new['ms'], new['tet'], new['OFF']

print('--- photo by photo: 470 against 469')
rows = []
for f in P469 / 'shots.txt', HERE / 'shots.txt':
    for l in f.read_text().split('\n'):
        if l and l[0] != '#': x = l.split(); y = [int(z) for z in x[2:]]; rows.append((int(x[0]), x[1], (y[0], y[1]), list(zip(y[4::2], y[5::2])), y[2], y[3]))
key = lambda r: (r['req'], r['order'], r['frames'], r['late']); most = lambda r: Counter(r['req']).most_common(1)[0][0]
def shot(P, r, files=()): he, cam, vf, plan, psz, man = r; return one(P, he, cam, vf, plan, psz, man, files=list(files))
half, more, dead, off, up, ch, day = [], [], [], [], [], [], []
for r in rows:
    a, b = shot(O, r), shot(N, r)
    if key(shot(N, r, [HALF])) != key(a): half.append(r)
    if key(b) != key(shot(O, r, [MORE])): more.append(r)
    if key(shot(N, r, [MORE])) != key(b): dead.append(r)
    if key(shot(N, r, [OFF['light']])) != key(shot(O, r, [OFF['light']])): off.append(r)
    if key(a) != key(b):
        ch.append((r, most(a), most(b)))
        if not (tet(most(b)) < tet(most(a)) and most(b)[1] >= 100 and most(b)[0] <= most(a)[0] and (a['order'], a['frames'], a['late']) == (b['order'], b['frames'], b['late']) and [x for x in a['req'] if x != most(a)] == [x for x in b['req'] if x != most(b)]): up.append(r)
        if tet(r[2]) <= 5e9 or len(r[3]) < 2: day.append(r)
print('    %d photos, %d changed' % (len(rows), len(ch)))
check('every photo as 469 took it with its "more" file (tested there with 12000 random cases)', more[:2], []); check('file for half way: every photo as 469', half[:2], []); check('off file: as 469 with it', off[:2], []); check('the old "more" file does nothing any more', dead[:2], [])
check('changed photos: less light, never below ISO 100, same frames in the same order, dark frame of GCam untouched', up[:2], []); check('nothing changes in daylight or without a dark frame in the plan', day[:2], [])
print('    light 470 / 469: ' + ', '.join('%.2f: %d' % (k / 20, n) for k, n in sorted(Counter(round(tet(c[2]) / tet(c[1]) * 20) for c in ch).items())))
for r in rows[-6:]:
    a, b = shot(O, r), shot(N, r); print('    %s cam %s viewfinder %-13s plan %-30s 469: %-13s 470: %-13s light x%.2f' % ('HDR+E ' if r[0] else 'normal', r[1], ms(r[2]), ' , '.join(ms(p) for p in r[3]), ms(most(a)), ms(most(b)), tet(most(b)) / tet(most(a))))
check('469 on this model = what his phone did (x96.txt)', [most(shot(O, r, [OFF['uw']])) for r in rows[-6:]], [(33851092, 421), (53941196, 347), (61797680, 335), (40885096, 520), (48644616, 240), (66666667, 201)])
# 12785778 x 559 / 33851092 = 211.1; no dark frame; no dark frame; 0.2 x 40885096 x 1274 / 40885096 = 254.8; 16584417 x 369 / 48644616 = 125.8; 15303207 x 424 = 6488559768 / 66666667 = 97.3: ISO 100, 64.89 ms
check('470 by hand', [most(shot(N, r, [OFF['uw']])) for r in rows[-6:]], [(33851092, 211), (53941196, 347), (61797680, 335), (40885096, 254), (48644616, 125), (64885597, 100)])

print('--- random viewfinders and plans: 470 against 469')
wrong = []; n = Counter()
for cam in '3', '4', '5':
    q, h, m, p = N(cam), N(cam, files=[HALF]), O(cam, files=[MORE]), O(cam)
    for _ in range(2500):
        c = new['case'](); F = c[0], c[1], c[2], c[3], c[4]; first = new['rnd'].random() < .3
        r = [d(x, *F, first=first) for d, x in ((new['decide'], q), (old['decide'], m), (new['decide'], h), (old['decide'], p))]; z = [{k: v for k, v in x.items() if k != 'line'} for x in r]
        if z[0] != z[1] or z[2] != z[3]: wrong.append((cam, c))
        n['darker than 469' if z[0] != z[3] else 'as 469'] += 1
        if r[0]['hit'] and not r[0]['line'][0].endswith('off: x96_light469_off.txt, half way as in 469: x96_light470_off.txt)'): wrong.append(('log', r[0]['line']))
print('    ' + ', '.join('%s %d' % k for k in sorted(n.items()))); check('7500 cases, with and without the file for half way', wrong[:1], [])

print('--- the checks of 469 (and in them those of 468 and 467) with the new default')
def sub(s, a, b): assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
t = SRC
t = sub(t, 'w = ca if man else darker(ca, vf, plan)\n', 'w = ca if man else darker(ca, vf, plan, all_the_way=True)\n')
t = sub(t, "    for files in [], [MORE]:\n", "    for files in ['%s'], []:\n" % HALF); t = sub(t, 'darker(a[\'reg\'], vf, plan, qs, bool(files))', "darker(a['reg'], vf, plan, qs, not files)"); t = sub(t, '* (1 if files else 2))', '* (2 if files else 1))')
# by hand: light of the dark frame, at least 0.2 of the plan, over the shutter of the regular frames: 19811378 x 335 / 50281932 = 131.99; 35677736 x 468 / 93021656 = 179.5; 0.2 x 852 = 170.4; 0.2 x 931 = 186.2; 0.2 x 37739704 x 950 / 66666667 = 107.6
for a, b in ('(50281932, 216)', '(50281932, 131)'), ('(93021656, 267)), (1', '(93021656, 179)), (1'), ('(39975016, 340)', '(39975016, 170)'), ('(34306844, 374)', '(34306844, 186)'), ('(66666667, 215)', '(66666667, 107)'): t = sub(t, a, b)
out = io.StringIO(); rc = None
try:
    with contextlib.redirect_stdout(out): load(D470, t, '__main__')
except SystemExit as e: rc = e.code
t = out.getvalue(); print('\n'.join('    | ' + l[:200] for l in t.split('\n') if l.startswith('WRONG') or 'share of the light' in l or 'photos:' in l)); check('469: %d checks' % t.count(' ok   '), (rc, 'all ok' in t), (False, True))
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
