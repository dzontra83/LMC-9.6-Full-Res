#!/usr/bin/env python3
"""Host execution of X96_257 warm257 (50 MP warm-up still request once per camera session, on the 3rd viewfinder
result). Reuses test_200.py's Dalvik interpreter. Usage: python3 test_257.py [classes5_257.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'const-class': R[r[0]] = a.split(', ')[1]\n"
    "        elif op == 'new-array': R[r[0]] = [0] * R[r[1]]\n"
    "        elif op == 'aput': R[r[1]][R[r[2]]] = R[r[0]]\n")
assert 'const-class' in src
g = {'__file__': str(here / 'test_200.py'), '__name__': 't257', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_257.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, base = g['run'], g['World'], g['call']
class Ses: pass
class Dev:
    def __init__(s, i): s.id = i
class B:
    def __init__(s): s.vals, s.built, s.targets = {}, 0, []
KEYS = {}
def call(w, sig, v):
    if 'Lacquire;->on()' in sig: return int(w.on50)
    if 'CameraCaptureSession;->getDevice' in sig: return w.dev
    if 'CameraDevice;->createCaptureRequest' in sig: w.tmpl = v[1]; b = B(); w.builders.append(b); return b
    if 'CameraDevice;->getId' in sig: return v[0].id
    if 'CaptureRequest$Key;-><init>' in sig: KEYS[id(v[0])] = v[1]; return None
    if 'Integer;->valueOf' in sig: return v[0]
    if 'ImageReader;->getSurface' in sig: return 'surf50'
    if 'Builder;->addTarget' in sig: v[0].targets.append(v[1]); return None
    if 'Builder;->set' in sig: v[0].vals[KEYS.get(id(v[1]), v[1])] = v[2]; return None
    if 'Builder;->build' in sig: v[0].built += 1; return ('req', v[0])
    if 'CameraCaptureSession;->capture(' in sig: w.caps.append((v[1], v[2], v[3])); return 1
    if 'String;->equals' in sig or 'Object;->equals' in sig: return int(v[0] == v[1])
    if 'toString' in sig and 'StringBuilder' not in sig: return str(v[0])
    if 'String;->concat' in sig: return v[0] + v[1]
    return base(w, sig, v)
g['call'] = call
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
def world(cam='3', on=True, markers=(), extra=None):
    ses = Ses(); w = World({'X96S': ses, 'X96R': object()}, markers=set(markers)); w.on50 = on; w.dev = Dev(cam)
    w.builders, w.caps = [], []
    if extra: w.props.update(extra)
    return w, ses
w, ses = world()
for k in range(5): run(w, 'warm257', [])
b = w.builders[0] if w.builders else None
check('3rd viewfinder result: one still request (template 2), only the 50 MP reader, vivo keys, no callback; once per session',
      len(w.caps) == 1 and w.tmpl == 2 and b.targets == ['surf50'] and b.vals.get('vivo.control.ai_highresolution') == 1
      and b.vals.get('com.vivo.current_ui_module') == 74 and not w.caps[0][1] and not w.caps[0][2]
      and w.props.get('X96WARM257') is ses and sum('X96_257 50 MP warm-up capture sent' in l for l in w.logs) == 1)
w2, _ = world(); run(w2, 'warm257', []); run(w2, 'warm257', []); check('before the 3rd result: nothing sent', w2.caps == [])
ses2 = Ses(); w.props['X96S'] = ses2
for k in range(3): run(w, 'warm257', [])
check('new session (reopen): warmed again on its 3rd result', len(w.caps) == 2 and w.props['X96WARM257'] is ses2)
w3, _ = world(markers={'x96_warm257_off.txt'})
for k in range(4): run(w3, 'warm257', [])
check('off marker: nothing sent', w3.caps == [] and 'X96WARM257' not in w3.props)
w4, _ = world(extra={'X96T': 123})
for k in range(4): run(w4, 'warm257', [])
check('burst in progress (X96T): nothing sent', w4.caps == [])
w5, _ = world(on=False)
for k in range(4): run(w5, 'warm257', [])
check('12 MP mode: nothing sent', w5.caps == [])
w6, _ = world(); w6.props.pop('X96S')
for k in range(4): run(w6, 'warm257', [])
check('no rear 50 MP session (front camera): nothing sent', w6.caps == [])
w7, _ = world(cam='9')
for k in range(3): run(w7, 'warm257', [])
check('teleconverter camera 9: extLensInfo set as in the burst', len(w7.caps) == 1 and w7.builders[0].vals.get('vivo.control.extLensInfo') is not None)
print(n, 'X96_257 checks PASS')
