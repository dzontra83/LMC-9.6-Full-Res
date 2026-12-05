#!/usr/bin/env python3
"""Host execution of X96_212..217 (217: GR1 / GR3 modes, mode list, Sabre quad hook state + log, SR stuck-pair repair) bal212 (214: 212 cap opt-in), freeze212, crg212 (final-RGB night pass + 213 shadow tint, native mocked), dlog213, probe213. Reuses test_200.py's Dalvik interpreter. Usage: python3 test_220.py [classes5_220.dex]  (220: GR1 MTK fix off via NoiseModelLock only; 219: sh219 per-ISO GR1 sharpness option + MTK fix log, 213 white point in the TINT line)"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'int-to-long': R[r[0]] = R[r[1]]\n",
                  "        elif op in ('int-to-long', 'long-to-int'): R[r[0]] = R[r[1]]\n"
                  "        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])\n"
                  "        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]\n"
                  "        elif op == 'add-int': R[r[0]] = R[r[1]] + R[r[2]]\n"
                  "        elif op == 'mul-int': R[r[0]] = R[r[1]] * R[r[2]]\n"
                  "        elif op in ('mul-int/lit8',): R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n"
                  "        elif op in ('add-int/lit16', 'add-int/lit8'): R[r[0]] = R[r[1]] + int(a.split(', ')[2])\n"
                  "        elif op in ('mul-int/lit16', 'mul-int/lit8'): R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n"
                  "        elif op in ('div-int/lit16', 'div-int/lit8'): R[r[0]] = int(R[r[1]] / int(a.split(', ')[2]))\n"
                  "        elif op in ('or-int/lit16', 'or-int/lit8'): R[r[0]] = R[r[1]] | int(a.split(', ')[2])\n")
src = src.replace("    if 'Long;->valueOf' in sig: return Long(v[0])\n",
                  "    if 'Long;->valueOf' in sig: return Long(v[0])\n"
                  "    if 'Integer;->intValue' in sig: return int(v[0])\n"
                  "    if 'Integer;->valueOf' in sig: return Integer(v[0])\n"
                  "    if 'System;->nanoTime' in sig: w.now += 7_000_000; return w.now\n"
                  "    if 'LX96Cfa187;->c(' in sig: w.native.append(tuple(v)); return 123\n"
                  "    if 'LX96Cfa187;->d(' in sig: return 1000 + v[0]\n"
                  "    if 'LX96Cfa187;->e(' in sig: w.native.append(('e',) + tuple(v)); return w.edge_rc\n"
                  "    if 'LX96Cfa187;->p(' in sig: w.native.append(('p',) + tuple(v)); return w.probe_rc\n"
                  "    if 'BufferUtils;->a(' in sig: return 0x5000_0000\n"
                  "    if 'Buffer;->capacity' in sig: return v[0].cap\n"
                  "    if 'currentTimeMillis' in sig: w.now += 1000; return w.now\n"
                  "    if 'Long;->longValue' in sig: return int(v[0])\n"
                  "    if 'Lprw;->g()' in sig: return [v[0].plane]\n"
                  "    if 'Lprv;->getBuffer' in sig: return v[0].buf\n"
                  "    if 'Lprv;->getRowStride' in sig: return v[0].rs\n"
                  "    if 'Pref;->MenuValue' in sig: return getattr(w, 'mode', 0) if v[0] == 'quick_save' else getattr(w, 'otherpref', 0)\n"
                  "    if 'LensValue;->SetLensKeyValue' in sig: return v[0] + '_main'\n"
                  "    if 'LX96Cfa187;->k(' in sig: w.native.append(('k',) + tuple(v)); return w.k_rc\n"
                  "    if 'LX96Cfa187;->s(' in sig: w.native.append(('s', v[0])); return w.s_rc\n"
                  "    if 'LX96Cfa187;->u(' in sig: return w.u.get(v[0], 0)\n"
                  "    if 'LX96Cfa187;->t(' in sig: w.native.append(('t', v[0], v[1])); return w.t_rc\n"
                  "    if 'GcamModuleJNI;->ShotParams_' in sig: w.jni.append((sig.split('->')[1].split('(')[0], v[0], v[2], v[3])); return None\n"
                  "    if 'Pref;->setKeyStringSync' in sig: w.prefs[v[0]] = v[1]; return None\n"
                  "    if 'Lmod/add;->onRestart' in sig: w.restarts += 1; return 0\n"
                  "    if 'DialogInterface;->dismiss' in sig: w.dismissed += 1; return None\n"
                  "    if 'String;->valueOf(I)' in sig: return str(v[0])\n"
                  "    if 'AlertDialog$Builder;-><init>' in sig: v[0].theme = v[2]; v[0].ctx = v[1]; return None\n"
                  "    if 'AlertDialog$Builder;->setTitle' in sig: v[0].title = v[1]; return v[0]\n"
                  "    if 'AlertDialog$Builder;->setSingleChoiceItems' in sig: v[0].items, v[0].sel, v[0].lst = list(v[1]), v[2], v[3]; return v[0]\n"
                  "    if 'AlertDialog$Builder;->setNegativeButton' in sig: v[0].neg = v[1]; return v[0]\n"
                  "    if 'AlertDialog$Builder;->show' in sig: w.dialogs.append(v[0]); return None\n"
                  "    if 'Lacquire;->mode217' in sig: return run(w, 'mode217', v)\n"
                  "    if 'Thread;->currentThread' in sig: return 'thread'\n"
                  "    if 'Thread;->getStackTrace' in sig: return list(getattr(w, 'stack', ['run', 'merge_method_set']))\n"
                  "    if 'StackTraceElement;->getMethodName' in sig: return v[0]\n"
                  "    if 'String;->equals' in sig: return int(v[0] == v[1])\n"
                  "    if 'Lacquire;->nml220' in sig: return run(w, 'nml220', v)\n"
                  "    if 'Lacquire;-><init>' in sig or 'Ljava/lang/Object;-><init>' in sig: return None\n"

                  "    if 'getExternalStoragePublicDirectory' in sig: return '/sdcard/' + v[0]\n"
                  "    if 'Ljava/io/File;-><init>' in sig: v[0].path = v[1] + '/' + v[2]; return None\n"
                  "    if 'ByteBuffer;->duplicate' in sig: return DupBuf(v[0])\n"
                  "    if 'Buffer;->position' in sig: v[0].pos = v[1]; return v[0]\n"
                  "    if 'Buffer;->limit' in sig: v[0].lim = v[1]; return v[0]\n"
                  "    if 'FileOutputStream;-><init>' in sig: v[0].file = v[1].path; w.files.append(v[1].path); return None\n"
                  "    if 'FileOutputStream;->getChannel' in sig: return v[0]\n"
                  "    if 'FileChannel;->write' in sig: n = min(v[1].lim - v[1].pos, 40_000_000); v[1].pos += n; w.written += n; return n\n"
                  "    if 'Buffer;->hasRemaining' in sig: return int(v[1 - 1].pos < v[0].lim)\n"
                  "    if 'FileOutputStream;->close' in sig: w.closed += 1; return None\n"
                  "    if 'Lacquire;->he200' in sig: return 1\n"
                  "    if 'Object;->equals' in sig: return int(v[0] == v[1])\n"
                  "    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]\n"
                  "    if 'StringBuilder;-><init>' in sig: return None\n"
                  "    if 'StringBuilder;->toString' in sig: return ''.join(v[0])\n"
                  "    if 'Map;->put' in sig or 'Properties;->put' in sig: v[0][v[1]] = v[2]; return None\n"
                  "    if 'Map;->get' in sig or 'Properties;->get' in sig: return v[0].get(v[1])\n")
src = src.replace("    if 'Pref;->MenuValue(' in sig: return w.mode\n", "    if 'Pref;->MenuValue(' in sig: return getattr(w, 'mtk', 1) if v[0] == 'lib_merge3_sabre_fix_key' else w.mode\n", 1)   # X96_219: MTK fix key
src = src.replace("else {} if 'ConcurrentHashMap' in a else object()", "else {} if 'ConcurrentHashMap' in a else Obj()")
src = src.replace("'Landroid/hardware/camera2/CaptureRequest;': True}[t])", "'Landroid/hardware/camera2/CaptureRequest;': True, 'Landroid/app/Activity;': isinstance(o, Act)}[t])")
src = src.replace("        elif op == 'check-cast': pass\n", "        elif op == 'check-cast': pass\n        elif op == 'new-array': R[r[0]] = [None] * R[r[1]]\n        elif op == 'array-length': R[r[0]] = len(R[r[1]])\n        elif op == 'aget-object': R[r[0]] = R[r[1]][R[r[2]]]\n        elif op == 'aput-object': R[r[1]][R[r[2]]] = R[r[0]]\n        elif op == 'int-to-char': R[r[0]] = chr(R[r[1]])\n        elif op.startswith('sput'): w.sputs[a.split('->')[1].split(':')[0]] = R[r[0]]\n", 1)
src = src.replace("        elif op == 'const-string':", "        elif op == 'const/high16': R[r[0]] = int(a.split(', ')[1].split('<<')[0], 16) << 16\n        elif op == 'sub-int/2addr': R[r[0]] = R[r[0]] - R[r[1]]\n        elif op == 'const-string':", 1)
assert "'lib_merge3_sabre_fix_key' else w.mode" in src and 'div-long/2addr' in src and 'else Obj()' in src and 'nanoTime' in src and 'Act)}' in src and 'int-to-char' in src
class _O: pass
class DupBuf:
    def __init__(s, b): s.src, s.pos, s.lim = b, 0, b.cap
class _Act: pass
g = {'Act': _Act, 'Obj': _O, 'DupBuf': DupBuf, '__file__': str(here / 'test_200.py'), '__name__': 't212', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_220.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, Integer = g['run'], g['World'], g['Integer']
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def both(et, iso, cam='3', mode=0, markers=('x96_ray212_on.txt',)):
    w = World({'X96ID': cam}, markers=set(markers)); i = run(w, 'balISO212', [et, None, iso, mode]); e = run(w, 'balET212', [et, None, iso, mode]); return e, i, w.logs
e, i, logs = both(50_000_000, 3115)
check('main ZSL 50 ms ISO 3115 -> 100 ms cap, ISO 800 (51%)', (e, i) == (100_000_000, 800) and logs[0].startswith('X96_212 RAY_ISO main ZSL ET=50000000 ISO=3115 -> ET=100000000 ISO=800 exposure kept=51%'))
e, i, _ = both(50_000_000, 1200); check('main ZSL ISO 1200 -> 75 ms ISO 800 (same exposure)', (e, i) == (75_000_000, 800))
e, i, logs = both(50_000_000, 800); check('main ISO 800 unchanged, no log', (e, i, logs) == (50_000_000, 800, []))
e, i, logs = both(30_000_000, 600, cam='5'); check('tele ISO 600 unchanged', (e, i, logs) == (30_000_000, 600, []))
e, i, logs = both(50_000_000, 3200, cam='5'); check('tele ZSL 50 ms ISO 3200 -> 66.7 ms cap, ISO 800 (33%)', (e, i) == (66_666_667, 800) and 'RAY_ISO tele ZSL' in logs[0] and logs[0].endswith('kept=33%'))
e, i, _ = both(40_000_000, 1000, cam='5'); check('tele ZSL 40 ms ISO 1000 -> 50 ms ISO 800', (e, i) == (50_000_000, 800))
e, i, logs = both(120_000_000, 2498, cam='3', mode=1); check('main HDR+E 120 ms ISO 2498 -> 200 ms cap ISO 800', (e, i) == (200_000_000, 800) and 'main HDR+E' in logs[0])
e, i, _ = both(60_000_000, 1600, cam='5', mode=1); check('tele HDR+E 60 ms ISO 1600 -> 120 ms ISO 800', (e, i) == (120_000_000, 800))
e, i, _ = both(250_000_000, 1600, cam='3', mode=1); check('ET already above the cap is never shortened', (e, i) == (250_000_000, 800))
e, i, logs = both(50_000_000, 3200, cam='4'); check('UW -> bal209 (1600 ceiling, 100 ms)', (e, i) == (100_000_000, 1600) and 'X96_209' in logs[0])
e, i, logs = both(50_000_000, 3200, markers=()); check('214 default (no x96_ray212_on) -> bal209 (main 1600)', (e, i) == (100_000_000, 1600) and 'X96_209' in logs[0])
e, i, logs = both(50_000_000, 3200, cam='5', markers=()); check('214 default tele -> bal209 (66.7 ms, ISO 2399)', (e, i) == (66_666_667, 2399))
e, i, logs = both(50_000_000, 3200, markers={'x96_iso_cap209_off.txt'}); check('214 default + 209 off -> unchanged', (e, i, logs) == (50_000_000, 3200, []))
# freeze212
w = World({'X96VISO': Integer(3115)}); run(w, 'freeze212', []); check('freeze212 copies X96VISO', w.props.get('X96SVISO212') == 3115)
w = World({}); run(w, 'freeze212', []); check('freeze212 without X96VISO: nothing', 'X96SVISO212' not in w.props)
# crg212 (native c mocked): args (J data, w, h, xs, ys, cs, ch)
def crg(props, markers=(), ch=3, on=True):
    w = World(props, markers=set(markers)); w.on50 = on; w.native = []
    s = run(w, 'crg212', [0x7000_0000, None, 8192, 6144, 3, 24576, 1, ch]); return s, w.native, w.logs
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(3115), 'X96VISO': Integer(100)})
check('frozen ISO 3115 -> s 246, chroma NR + pink fix + tint, tint log', s == 246 and nat == [(0x7000_0000, None, 8192, 6144, 3, 24576, 1, 246, 15)] and logs[0].startswith('X96_212 NIGHT_RGB s=246 flags=15 viewfinderISO=3115 changed=123 ms=7') and logs[1] == 'X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied, white point (B-Y)/Y (R-Y)/Y x1000: 1030 1031 1032 1033 1034 1035 1036 1037 1038')
s, nat, _ = crg({'X96ID': '5', 'X96VISO': Integer(6400)}); check('live X96VISO fallback, s clamped 256', s == 256 and nat[0][7:] == (256, 15))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(400)}); check('bright (ISO 400): s 0, pink + tint + deep-shadow NR', s == 0 and nat[0][7:] == (0, 14))
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(400)}, markers={'x96_hlpink212_off.txt', 'x96_tint213_off.txt', 'x96_shadowcnr215_off.txt'}); check('bright + pink, tint, shadow off: no native call', (s, nat, logs) == (0, [], []))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(400)}, markers={'x96_hlpink212_off.txt'}); check('bright + pink off: tint + deep-shadow NR', nat[0][7:] == (0, 12))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, markers={'x96_cnr212_off.txt'}); check('cnr off: pink + tint + deep-shadow, s kept', s == 256 and nat[0][7:] == (256, 14))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, markers={'x96_ray212_off.txt'}); check('ray off: s 0, pink + tint + deep-shadow', s == 0 and nat[0][7:] == (0, 14))
s, nat, logs = crg({'X96ID': '1', 'X96SVISO212': Integer(3200)}); check('front camera: nothing', (s, nat, logs) == (0, [], []))
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, ch=1); check('1 channel: nothing', (s, nat, logs) == (0, [], []))
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, on=False); check('X96 off: nothing', (s, nat, logs) == (0, [], []))
# probe213 (ByteBuffer, rs, w, h, quad)
class BBuf:
    def __init__(s, cap, direct=True): s.cap, s.direct, s.ro = cap, direct, False
def probe(buf, rs=16384, w=8192, h=6144, quad=1, markers=(), rc=1):
    wd = World({'X96ID': '3'}, markers=set(markers)); wd.native = []; wd.probe_rc = rc
    run(wd, 'probe213', [buf, rs, w, h, quad]); return wd.native, wd.logs
nat, logs = probe(BBuf(16384 * 6144))
check('probe213: native p(addr, w, h, rs, quad) and the 21-value log', nat == [('p', 0x5000_0000, None, 8192, 6144, 16384, 1)] and logs[0].startswith('X96_213 RAW_PROBE id=3 quad=1 |') and logs[0].endswith(' '.join(str(1000 + i) for i in range(2, 23))))
nat, logs = probe(BBuf(16384 * 6144), rc=0); check('probe213: rate-limited -> no log', len(nat) == 1 and logs == [])
nat, logs = probe(BBuf(100)); check('probe213: small buffer -> no native call', (nat, logs) == ([], []))
nat, logs = probe(BBuf(16384 * 6144), rs=1000); check('probe213: row stride < 2w -> no native call', (nat, logs) == ([], []))
nat, logs = probe(BBuf(16384 * 6144, direct=False)); check('probe213: heap buffer -> no native call', (nat, logs) == ([], []))
nat, logs = probe(BBuf(16384 * 6144), markers={'x96_probe213_off.txt'}); check('probe213: off marker', (nat, logs) == ([], []))
# dump214 (frame, w, h, quad)
class Plane:
    def __init__(s, buf, rs): s.buf, s.rs = buf, rs
class Frame:
    def __init__(s, plane, ts): s.plane, s.ts = plane, ts
Prw_ = g['Prw']
def dump(props, markers=('x96_rawdump214_on.txt',), w_=8160, h_=6128, quad=1, cap=16384 * 6128, now=100_000):
    wd = World(props, markers=set(markers)); wd.native = []; wd.files = []; wd.written = 0; wd.closed = 0; wd.now = now; wd.mode = 0
    fr = Prw_(); fr.planes = [Plane(BBuf(cap), 16384)]; fr.ts = 1234567
    run(wd, 'dump214', [fr, w_, h_, quad]); return wd
wd = dump({'X96ID': '3', 'X96ZET': g['Long'](100_000_000), 'X96ZISO': Integer(1600)})
check('dump214: file name, whole frame written in chunks, closed, two log lines',
      wd.files == ['/sdcard/Download/X96RAW_1234567_id3_8160x6128_rs16384_q1_m0.raw16'] and wd.written == 16384 * 6128 and wd.closed == 1
      and wd.logs[0].startswith('X96_214 RAW_DUMP saved Download/X96RAW_1234567_id3_8160x6128_rs16384_q1_m0.raw16 bytes=100401152 ms=1000')
      and wd.logs[1].startswith('X96_214 RAW_DUMP meta X96ZET=100000000 X96ZISO=1600'))
wd = dump({'X96ID': '3', 'X96DUMP214': g['Long'](99_000)}); check('dump214: within 8 s of the last dump -> nothing', wd.files == [] and wd.logs == [])
wd = dump({'X96ID': '3', 'X96DUMP214': g['Long'](80_000)}); check('dump214: 8 s later -> dumps again', len(wd.files) == 1)
wd = dump({'X96ID': '3'}, markers=()); check('dump214: no marker -> nothing', wd.files == [] and wd.logs == [])
wd = dump({'X96ID': '4'}, w_=8192 | (5 << 16)); check('dump214: UW packed width -> nothing', wd.files == [])
wd = dump({'X96ID': '3'}, cap=1000); check('dump214: buffer smaller than rs*h -> nothing', wd.files == [])
# edge215 (ByteBuffer, rs, w, h)
def edge(buf, rc, markers=()):
    wd = World({'X96ID': '5'}, markers=set(markers)); wd.native = []; wd.edge_rc = rc
    run(wd, 'edge215', [buf, 16384, 8192, 6144]); return wd.native, wd.logs
nat, logs = edge(BBuf(16384 * 6144), 65536 + 32)
check('edge215: native e(addr, w, h, rs), log with 32 columns', nat == [('e', 0x5000_0000, None, 8192, 6144, 16384)] and logs == ['X96_216 EDGE_FILL 32 columns, 0 rows filled (RAW smaller than its buffer)'])
nat, logs = edge(BBuf(16384 * 6144), 65536 + 32 + 512 * 16)
check('edge216: main frame -> 32 columns, 16 rows in the log', logs == ['X96_216 EDGE_FILL 32 columns, 16 rows filled (RAW smaller than its buffer)'])
nat, logs = edge(BBuf(16384 * 6144), 65536 + 512 * 16)
check('edge216: rows only', logs == ['X96_216 EDGE_FILL 0 columns, 16 rows filled (RAW smaller than its buffer)'])
hg = (here / 'helper_gen.py').read_text()
pass  # moved to X96_217 checks below
if 0: check('edge216: called on GR, SR and the ER output', hg.count("'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_215") == 1 and "[6, 7, 9, 10])   # X96_216 (SR)" in hg and "[8, 4, 9, 10])   # X96_216 (ER output)" in hg)
nat, logs = edge(BBuf(16384 * 6144), 32); check('edge215: filled, rate-limited -> no log', len(nat) == 1 and logs == [])
nat, logs = edge(BBuf(16384 * 6144), 0); check('edge215: nothing to fill -> no log', len(nat) == 1 and logs == [])
nat, logs = edge(BBuf(100), 65568); check('edge215: small buffer -> no native call', nat == [])
nat, logs = edge(BBuf(16384 * 6144), 65568, markers={'x96_edge215_off.txt'}); check('edge215: off marker', nat == [])
# ---------------- X96_217
def W217(mode=0, props=None, markers=(), **kw):
    w = World(props or {'X96ID': '3'}, markers=set(markers)); w.native = []; w.mode = mode; w.prefs = {}; w.restarts = 0; w.dismissed = 0
    w.dialogs = []; w.sputs = {}; w.k_rc = 0; w.s_rc = 1; w.u = {}; w.t_rc = 0; w.jni = []; w.on50 = True; w.otherpref = 1   # LMC merge pref = 1 (Sabre), as the owner's
    for k, v in kw.items(): setattr(w, k, v)
    return w
for mode, lab, cfa, m3, eq in ((0, 'ER', 0, 0, 0), (1, 'SR', 0, 0, 0), (2, 'GR3', 5, 1, 1), (3, 'GR1', 5, 0, 0)):
    w = W217(mode); w.on50 = True; w.props.update({'X96SM': '3', 'X96CAM': '3'})
    check(f'mode {mode}: label {lab}', run(w, 'toString', [None]) == lab)
    check(f'mode {mode}: quad CFA {cfa} (hashCode)', run(w, 'hashCode', [None]) == cfa)
    check(f'mode {mode}: RAW10 / merge-3 frames (m3) = {m3}', run(w, 'm3', []) == m3)
    check(f'mode {mode}: merge 3 + Sabre MTK fix off (equals) = {eq}', run(w, 'equals', [None, None]) == eq)
# panel list: equals(Activity) -> mode217 dialog, nothing else
w = W217(3); act = g['Act'](); r = run(w, 'equals', [None, act])
d = w.dialogs[0] if w.dialogs else None
check('equals(Activity) -> mode list dialog (LMC theme, 4 entries, current GR1 selected), returns false',
      r == 0 and d is not None and d.ctx is act and d.theme == 2132083138 and d.title == '50 MP mode' and len(d.items) == 4 and d.items[3].startswith('GR1') and d.items[2].startswith('GR3') and d.sel == 3 and d.neg == 'Cancel')
w = W217(7); run(w, 'equals', [None, g['Act']()]); check('stored mode out of range -> ER selected', w.dialogs[0].sel == 0)
for which in (0, 3):
    w = W217(1); run(w, 'onClick', [None, 'dlg', which])
    check(f'list choice {which}: quick_save saved with commit, fast restart, dismissed, logged',
          w.prefs == {'quick_save': str(which)} and w.sputs == {'camera_fast_restart': 1} and w.restarts == 1 and w.dismissed == 1 and w.logs[0].startswith(f'X96_217 50 MP mode -> {which} '))
w = W217(1); run(w, 'onClick', [None, 'dlg', -2]); check('Cancel button (which < 0): nothing', w.prefs == {} and w.restarts == 0)
w = W217(1); run(w, 'onClick', [None, 'dlg', 4]); check('which > 3: nothing', w.prefs == {} and w.restarts == 0)
# sq217: hook on by default, force opt-in, off marker; logs only when the install result changes
w = W217(3, s_rc=1); run(w, 'sq217', []); check('sq217: on (mode 1), logs rc', w.native[1:] == [('s', 1)] and w.logs[0].startswith('X96_217 SABRE_QUAD hook rc=1 mode=1'))
w = W217(3, s_rc=1, u={0: 1}); run(w, 'sq217', []); check('sq217: already installed -> no log', w.native[1:] == [('s', 1)] and w.logs == [])
w = W217(3, s_rc=1, markers={'x96_sabreforcequad217_on.txt'}); run(w, 'sq217', []); check('sq217: force marker -> mode 3', w.native[1:] == [('s', 3)])
w = W217(3, s_rc=0, markers={'x96_sabrequad217_off.txt'}); run(w, 'sq217', []); check('sq217: off marker -> mode 0, no log', w.native[1:] == [('s', 0)] and w.logs == [])
w = W217(3, s_rc=-6); run(w, 'sq217', []); check('sq217: install failure logged', w.logs[0].startswith('X96_217 SABRE_QUAD hook rc=-6'))
# GR1 Sabre sharpness x1.15 (50 MP GR1 only), restored elsewhere
w = W217(3, t_rc=54, u={0: 1}); run(w, 'sq217', []); check('sharp: GR1 50 MP -> t(1, 1150), logged', w.native[0] == ('t', 1, 1150) and w.logs == ['X96_217 SABRE_SHARP x1.15 (GR1) written to 54 of LMC Sabre Sharp Tuning L/Radius/Details 1-18 (54 values; < 0 = error)'])
w = W217(3, t_rc=0, u={0: 1}); run(w, 'sq217', []); check('sharp: GR1 again, nothing new -> no log', w.native[0] == ('t', 1, 1150) and w.logs == [])
w = W217(3, t_rc=54, u={0: 1}, on50=False); run(w, 'sq217', []); check('sharp: GR1 in 12 MP -> restore', w.native[0] == ('t', 0, 1150) and w.logs[0].startswith('X96_217 SABRE_SHARP restored (not GR1): 54'))
for m in (0, 1, 2):
    w = W217(m, t_rc=0, u={0: 1}); run(w, 'sq217', []); check(f'sharp: mode {m} -> restore only (t(0))', w.native[0] == ('t', 0, 1150) and w.logs == [])
w = W217(3, t_rc=54, u={0: 1}, markers={'x96_sabresharp217_off.txt'}); run(w, 'sq217', []); check('sharp: off marker -> restore', w.native[0] == ('t', 0, 1150))
# GR1 = GR3 + Sabre: merge 1 forced on the shot, Bento force and TCR as GR3
for k, (name, regs, ins, code) in list(g['METHODS'].items()):
    for pc, (op, a_) in list(code.items()):
        if op == 'iget-wide': code[pc] = ('iget-object', a_)
class SP217:
    def __init__(s): s.a = 0xABC
sp = SP217()
w = W217(3, props={'X96CAM': '3'}); run(w, 'merge217', [sp]); check('merge217: GR1 rear 50 MP -> merge_method_override 1', w.jni == [('ShotParams_merge_method_override_set', 0xABC, sp, 1)] and w.logs == ['X96_217 GR1 (50 MP): merge_method_override 1 (Sabre)'])
for m in (0, 1, 2):
    w = W217(m, props={'X96CAM': '3'}); run(w, 'merge217', [sp]); check(f'merge217: mode {m} -> nothing (GR3 keeps LMC merge_method_set 3)', w.jni == [])
w = W217(3, props={'X96CAM': '1'}); run(w, 'merge217', [sp]); check('merge217: front camera -> nothing', w.jni == [])
w = W217(3, props={'X96CAM': '3'}, on50=False); run(w, 'merge217', [sp]); check('merge217: 12 MP -> nothing', w.jni == [])
w = W217(3); run(w, 'bento192', [sp]); check('Bento force ZSL: not in GR1 by default (blown-out with Sabre)', w.jni == [])
w = W217(3, markers={'x96_gr1_bento217_on.txt'}); run(w, 'bento192', [sp]); check('Bento force ZSL: GR1 with x96_gr1_bento217_on.txt', len(w.jni) == 2)
w = W217(2); run(w, 'bento192', [sp]); check('Bento force ZSL: GR3 unchanged', len(w.jni) == 2)
w = W217(3, markers={'x96_bento_ersr201_on.txt'}); run(w, 'bento192', [sp]); check('Bento force: the ER/SR 201 marker does not switch GR1 on', w.jni == [])
check('TCR: GR1 as GR3', run(W217(3), 'tcr192', []) == 1)
hg0 = (here / 'helper_gen.py').read_text()
check('noise model: GR1 routed to the GR3 x0.5 path; apply hook calls merge217 after bento192',
      "a.c4(6, 3); a.b22(0x32, 7, 6, 'nzh')   # X96_217: GR1 = GR3 noise model" in hg0 and "'bento192','('+OBJ+')V'),[13]); a.inv(0x71,g.M(ME,'merge217'" in hg0)
# sqlog217: GR1 only; counters; compile log when a rewrite failed
w = W217(3, u={0: 1, 7: 1, 1: 40, 8: 2, 9: 2, 2: 4, 3: 2, 4: 2, 10: 4}); run(w, 'sqlog217', [])
check('sqlog217 (GR1): counters', w.logs == ['X96_217 SABRE_QUAD hook=1 on=1 force=0 shaderSources=40 sabreMerge=2 sabreGuide=2 quadBayer=4 mergeQuadFixed=2 guideQuadFixed=2 compiledOK=4 compileFailedPutBack=0 forcedQuad=0 tableFull=0'])
logu = {0: 1, 5: 1}; logu.update({100 + i: ord(c) for i, c in enumerate('0:12: error')})
w = W217(3, u=logu); run(w, 'sqlog217', []); check('sqlog217: compile failure -> its log appended', w.logs[0].endswith('compileFailedPutBack=1 forcedQuad=0 tableFull=0 | log: 0:12: error'))
w = W217(2, u={0: 1}); run(w, 'sqlog217', []); check('sqlog217: GR3 -> no log', w.logs == [])
# srdef217: main camera, native k(addr, w, h, rs), log only when something was fixed
def sr(cam='3', rc=0, markers=(), buf=None):
    w = W217(1, props={'X96ID': cam}, markers=markers, k_rc=rc); run(w, 'srdef217', [buf or BBuf(16384 * 6144), 16384, 8192, 6144]); return w
w = sr(rc=6); check('srdef217: main SR -> native k, log fixed=6', w.native == [('k', 0x5000_0000, None, 8192, 6144, 16384)] and w.logs == ['X96_217 SR_DEFECT fixed=6'])
w = sr(rc=0); check('srdef217: nothing fixed -> no log', len(w.native) == 1 and w.logs == [])
w = sr(cam='5', rc=6); check('srdef217: tele -> nothing', w.native == [] and w.logs == [])
w = sr(rc=6, markers={'x96_hotpix209_off.txt'}); check('srdef217: hot-pixel off marker -> nothing', w.native == [])
w = sr(rc=6, buf=BBuf(100)); check('srdef217: small buffer -> nothing', w.native == [])
hg = (here / 'helper_gen.py').read_text()
check('edge fill on GR, SR and the ER output; SR defect repair; GR hot photosites; GR1 skips the RAW10 pack',
      "[6, 7, 9, 10])   # X96_215" in hg and "[6, 7, 9, 10])   # X96_216 (SR)" in hg and "[8, 4, 9, 10])   # X96_216 (ER output)" in hg
      and "'srdef217', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217" in hg and "'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217" in hg
      and "a.b21(0x38, 11, 'plain')   # X96_217: GR1 = RAW16" in hg)
# X96_219 sh219(iso): GR1 shot log (ISO, LMC Sabre MTK fix setting); per-ISO sharpness only with the option file
OPT = 'x96_any_other_marker.txt'   # rev 2: per-ISO on by default; off marker below
OFF = 'x96_gr1_sharpiso219_off.txt'
for iso, milli in ((50, 1150), (799, 1150), (800, 1075), (1250, 1075), (1599, 1075), (1600, 1000), (6400, 1000)):
    w = W217(3, markers={OPT}, t_rc=54); run(w, 'sh219', [iso])
    check(f'sh219: option, ISO {iso} -> t(1, {milli})', w.native == [('t', 1, milli)] and w.logs == [f'X96_219 GR1 shot iso={iso} Sabre MTK fix pref=1 (GR1: off) | per-ISO sharpness x{milli}/1000, values changed: 54'])
w = W217(3, t_rc=54); run(w, 'sh219', [1250]); check('sh219: default (no marker) -> per-ISO t(1, 1075)', w.native == [('t', 1, 1075)])
w = W217(3, markers={OFF}, t_rc=54); run(w, 'sh219', [1250]); check('sh219: off marker -> no native call, log says x1.15 from open', w.native == [] and w.logs == ['X96_219 GR1 shot iso=1250 Sabre MTK fix pref=1 (GR1: off) | sharpness x1.15 from open (per-ISO off: x96_gr1_sharpiso219_off.txt)'])
w = W217(3, markers={OPT, 'x96_sabresharp217_off.txt'}); run(w, 'sh219', [1250]); check('sh219: sharpness off marker wins', w.native == [] and w.logs[0].endswith('| GR1 sharpness off (x96_sabresharp217_off.txt)'))
w = W217(3, markers={OPT}, mtk=0); run(w, 'sh219', [100]); check('sh219: MTK fix 0 logged', w.logs[0].startswith('X96_219 GR1 shot iso=100 Sabre MTK fix pref=0 (GR1: off) |'))
for m in (0, 1, 2):
    w = W217(m, markers={OPT}); run(w, 'sh219', [1250]); check(f'sh219: mode {m} -> nothing', w.native == [] and w.logs == [])
w = W217(3, markers={OPT}, on50=False); run(w, 'sh219', [1250]); check('sh219: GR1 in 12 MP -> nothing', w.native == [] and w.logs == [])
check('sh219 called at the X96_076 per-ISO site with the requested ISO', "a.inv(0x71, g.M(ME, 'sh219', '(I)V'), [13])   # X96_219" in hg)
# X96_220: GR1 -> equals() true only inside RamPatcher.NoiseModelLock (Sabre MTK fix off), merge_method_set keeps merge 1
def eq220(mode, stack, markers=()):
    w = W217(mode, markers=markers); w.props.update({'X96SM': '3', 'X96CAM': '3'}); w.stack = stack; r = run(w, 'equals', [None, None]); return r, w.logs
r, logs = eq220(3, ['run', 'NoiseModelLock', 'onCreate']); check('220: GR1 + NoiseModelLock -> MTK fix off (true), logged', r == 1 and logs == ['X96_220 GR1 (50 MP): Sabre MTK fix off (RamPatcher.NoiseModelLock)'])
r, logs = eq220(3, ['run', 'merge_method_set', 'apply']); check('220: GR1 + merge_method_set -> false (merge 1 kept)', r == 0 and logs == [])
r, logs = eq220(3, ['NoiseModelLock'], markers={'x96_gr1_mtkfix220_on.txt'}); check('220: GR1 + marker -> pref kept (false)', r == 0 and logs == [])
r, logs = eq220(2, ['run', 'merge_method_set']); check('220: GR3 unchanged (true, X96_116 log)', r == 1 and logs[0].startswith('X96_116 GR (50 MP): merge 3 + Sabre MTK fix off'))
for m in (0, 1):
    r, logs = eq220(m, ['NoiseModelLock']); check(f'220: mode {m} + NoiseModelLock -> false', r == 0 and logs == [])
w = W217(3, markers={'x96_gr1_mtkfix220_on.txt'}, t_rc=54); run(w, 'sh219', [1250]); check('220: GR1 shot log with marker says pref kept', 'Sabre MTK fix pref=1 (GR1: pref kept) |' in w.logs[0])
print(n, 'X96_212..220 checks PASS')
