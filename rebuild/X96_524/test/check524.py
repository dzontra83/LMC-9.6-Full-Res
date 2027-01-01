"""Runs list524.c (GCam's own exposure search with its list and with the taught one) with both libraries out of the finished APK, and reads the log lines back with scene524.py.
python3 check524.py XENIUS_X96_524_UNSIGNED.apk        (gcc, numpy, opencv, PIL). Scenes: 124 of GCam's own for the highlights; for the room 62 that lie between two of GCam's own and 62 between two of the owner's examples."""
import os, re, struct, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
import numpy as np
ME = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ME))
from scene524 import REC, lines, load


def between(D, n, rng):
    k = np.sort(rng.choice(np.nonzero(D['T'] > 0)[0][:-3], n, False)); a = D[k].copy(); b = D[k + 1 + rng.integers(0, 2, n)]; a['h'] = (a['h'].astype(int) + b['h']) // 2; a['sb'] = (a['sb'] + b['sb']) / 2; a['clip'] = np.maximum(a['clip'], 0); return a


if __name__ == '__main__':
    apk = sys.argv[1]; F = ME.parents[1] / 'X96_523/test/finish'; rng = np.random.default_rng(524); L = load(apk); own = []
    for l in (ME.parent / 'native/own524.inc').read_text().splitlines()[1:]: v = [float(x) for x in re.findall(r'-?[\d.]+', l)]; r = np.zeros(1, REC)[0]; r['T'], r['sb'], r['clip'], r['tag'] = v[:4]; r['h'] = v[4:]; own.append(r)
    with ZipFile(apk) as z: b = z.read('lib/arm64-v8a/libgcastartup.so'); S = np.frombuffer(b, REC, 5008, 0x1968fd0 + 24); arm = z.read('lib/arm64-v8a/libx96learn524.so')
    s = np.concatenate([between(S, 124, rng), between(L, 62, rng), between(np.array(own), 62, rng)])
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); (t / 'g.so').write_bytes(b); (t / 'l.so').write_bytes(arm); (t / 's').write_bytes(struct.pack('<2i', 124, 124) + s.tobytes())
        subprocess.run(['gcc', '-O2', '-march=native', '-fexcess-precision=16', '-ffp-contract=off', '-fno-strict-aliasing', '-w', '-DOURS', '-I', F, '-o', t / 'x', ME / 'list524.c', F / 'a64.c', F / 'elf.c', F / 'bt.c', '-lm'], check=True)
        p = subprocess.run([t / 'x', t / 's', '124'], env=dict(os.environ, GCAM=str(t / 'g.so'), ARM=str(t / 'l.so')), capture_output=True, text=True); print(p.stdout, end='')
        (t / 'log').write_text(''.join('1798636635964 X96_524 scene, %s\n' % l.strip() for l in p.stdout.splitlines() if re.match(r'\s+(room|highlights): ', l))); q = list(lines(t / 'log')); i = [k for *_, r in q for k in range(124) if (r['h'] == s[k]['h']).all() and abs(r['sb'] - s[k]['sb']) < 1e-6]
    good = p.returncode == 0 and len(q) >= 4 and len(i) >= len(q); print('ok    ' if len(i) >= len(q) >= 4 else 'WRONG ', 'the scenes can be read out of the log again: %d lines, %d scenes found' % (len(q), len(i))); print('all right' if good else 'WRONG'); sys.exit(not good)
