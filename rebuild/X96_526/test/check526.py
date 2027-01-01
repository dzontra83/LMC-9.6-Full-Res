"""What the native code of 526 does, with both of its libraries and GCam's own out of the finished APK, in the ARM64 interpreter of ../X96_523/test/finish.
python3 check526.py XENIUS_X96_526_UNSIGNED.apk [learn|near]       (gcc, numpy, opencv, PIL; a quarter of an hour)
learn: list526.c, GCam's own exposure search with its list and with the taught one, in different shares; the log lines are read back with scene526.py. Scenes: 124 of GCam's own for the highlights; for the room 62 that lie between two of GCam's
own and 62 between two of the owner's examples.
near: align526.c, GCam's own burst alignment with near526.c in it, on frames of draw526.py; edge526.c, the same code at the edges of memory (with the compiler's own checks)."""
import os, re, struct, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
import numpy as np
ME = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(ME), str(ME.parents[1] / 'X96_524/test')]
from scene524 import REC, load
from scene526 import lines


def between(D, n, rng):
    k = np.sort(rng.choice(np.nonzero(D['T'] > 0)[0][:-3], n, False)); a = D[k].copy(); b = D[k + 1 + rng.integers(0, 2, n)]; a['h'] = (a['h'].astype(int) + b['h']) // 2; a['sb'] = (a['sb'] + b['sb']) / 2; a['clip'] = np.maximum(a['clip'], 0); return a


def near(apk):
    from draw526 import frames
    F = ME.parents[1] / 'X96_523/test/finish'; f, truth = frames()
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); f.tofile(t / 'f'); truth.tofile(t / 't')
        with ZipFile(apk) as z: (t / 'g.so').write_bytes(z.read('lib/arm64-v8a/libgcastartup.so')); (t / 'n.so').write_bytes(z.read('lib/arm64-v8a/libx96near526.so'))
        subprocess.run(['gcc', '-O2', '-march=native', '-fexcess-precision=16', '-ffp-contract=off', '-fno-strict-aliasing', '-w', '-DOURS', '-I', F, '-o', t / 'x', ME / 'align526.c', F / 'a64.c', F / 'elf.c', F / 'bt.c', '-lm'], check=True)
        subprocess.run(['gcc', '-g', '-O1', '-msse4.1', '-ffp-contract=off', '-fsanitize=address,undefined', '-fno-sanitize-recover=all', '-Wall', '-Wno-misleading-indentation', '-Wno-unused-function', '-o', t / 'e', ME / 'edge526.c', '-lm'], check=True)
        a = subprocess.run([t / 'x', t / 'f', str(f.shape[2]), str(f.shape[1]), str(f.shape[0]), t / 't'], env=dict(os.environ, GCAM=str(t / 'g.so'), ARM=str(t / 'n.so')), stderr=subprocess.DEVNULL).returncode; b = subprocess.run([t / 'e', '120', '1']).returncode; return a or b


if __name__ == '__main__' and sys.argv[2:] != ['learn'] and near(sys.argv[1]): sys.exit('WRONG')
if __name__ == '__main__' and sys.argv[2:] != ['near']:
    apk = sys.argv[1]; F = ME.parents[1] / 'X96_523/test/finish'; rng = np.random.default_rng(524); L = load(apk); own = []
    for l in (ME.parent / 'native/own526.inc').read_text().splitlines()[1:]: v = [float(x) for x in re.findall(r'-?[\d.]+', l)]; r = np.zeros(1, REC)[0]; r['T'], _, r['sb'], r['clip'], r['tag'] = v[:5]; r['h'] = v[5:]; own.append(r)
    with ZipFile(apk) as z: b = z.read('lib/arm64-v8a/libgcastartup.so'); S = np.frombuffer(b, REC, 5008, 0x1968fd0 + 24); arm = z.read('lib/arm64-v8a/libx96learn524.so')
    s = np.concatenate([between(S, 124, rng), between(L, 62, rng), between(np.array(own), 62, rng)])
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); (t / 'g.so').write_bytes(b); (t / 'l.so').write_bytes(arm); (t / 's').write_bytes(struct.pack('<2i', 124, 124) + s.tobytes())
        subprocess.run(['gcc', '-O2', '-march=native', '-fexcess-precision=16', '-ffp-contract=off', '-fno-strict-aliasing', '-w', '-DOURS', '-I', F, '-o', t / 'x', ME / 'list526.c', F / 'a64.c', F / 'elf.c', F / 'bt.c', '-lm'], check=True)
        p = subprocess.run([t / 'x', t / 's', '124'], env=dict(os.environ, GCAM=str(t / 'g.so'), ARM=str(t / 'l.so')), capture_output=True, text=True); print(p.stdout, end='')
        (t / 'log').write_text(''.join('1798636635964 X96_524 scene, %s\n' % l.strip() for l in p.stdout.splitlines() if re.match(r'\s+(room|highlights): light', l))); q = list(lines(t / 'log')); i = [k for *_, r in q for k in range(124) if (r['h'] == s[k]['h']).all() and abs(r['sb'] - s[k]['sb']) < 1e-6]
    good = p.returncode == 0 and len(q) >= 3 and len(i) >= len(q); print('ok    ' if len(i) >= len(q) >= 3 else 'WRONG ', 'the scenes can be read out of the log again: %d lines, %d scenes found' % (len(q), len(i))); print('all right' if good else 'WRONG'); sys.exit(not good)
