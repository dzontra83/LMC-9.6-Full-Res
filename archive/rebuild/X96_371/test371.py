#!/usr/bin/env python3
"""X96_371 test: run the BUILT acquire.gpu235 (not a re-implementation) in a small Dalvik interpreter.

  python3 test371.py [classes5.dex]          (default: ./classes5.dex; X96_370's classes5 must fail)

For every combination of the switch files it checks the mode handed to X96Cfa187.w(I) (bit 1 = 235 LOW priority,
2 = 239 draw split, 4 = 240 Sabre capture) and the rc log line (only when the rc changes).
"""
import sys, struct as s, itertools
from pathlib import Path

D = Path(__file__).resolve().parent
data = Path(sys.argv[1] if len(sys.argv) > 1 else D / 'classes5.dex').read_bytes()
ctx = {'data': data, '__name__': 'x'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], ctx)
strings, methods, codes, ins, u4 = ctx['strings'], ctx['methods'], ctx['codes'], ctx['ins'], ctx['u4']
GPU = [i for i, m in enumerate(methods) if m[0] == 'Lacquire;' and m[1] == 'gpu235']
assert len(GPU) == 1; GPU = GPU[0]
def sx(v, n): return v - (1 << n) if v & (1 << (n - 1)) else v


def run(files, prev_rc, rc):
    w = list(s.unpack_from('<%dH' % u4(codes[GPU] + 12), data, codes[GPU] + 16)); pcs = dict(ins(w))
    r, pc, res, calls, logs = {}, 0, None, [], []
    for _ in range(500):
        x = pcs[pc]; op = x[0] & 255; a = (x[0] >> 8) & 255; A4, B4 = (x[0] >> 8) & 15, x[0] >> 12; nxt = pc + len(x)
        if op in (0x0a, 0x0c): r[a] = res
        elif op == 0x12: r[A4] = sx(B4, 4)
        elif op == 0x13: r[a] = sx(x[1], 16)
        elif op == 0x1a: r[a] = strings[x[1]]
        elif op == 0x22: r[a] = {'sb': ''}
        elif op == 0x29: nxt = pc + sx(x[1], 16)
        elif op == 0x32:
            if r[A4] == r[B4]: nxt = pc + sx(x[1], 16)
        elif op in (0x38, 0x39):
            if (r[a] == 0) == (op == 0x38): nxt = pc + sx(x[1], 16)
        elif op == 0xde: r[a] = r[x[1] & 255] | sx(x[1] >> 8, 8)          # or-int/lit8
        elif op == 0x0e: return calls, logs
        elif op in (0x6e, 0x70, 0x71):
            n = x[0] >> 12; argv = [r.get((x[2] >> (4 * i)) & 15) for i in range(n)]
            c, nm = methods[x[1]][0], methods[x[1]][1]; key = c + '->' + nm
            if key == 'Lacquire;->flag154': res = int(argv[0] in files)
            elif key == 'LX96Cfa187;->u': assert argv == [21]; res = prev_rc
            elif key == 'LX96Cfa187;->w': calls.append(argv[0]); res = rc
            elif key == 'Ljava/lang/StringBuilder;-><init>': res = None
            elif key == 'Ljava/lang/StringBuilder;->append': argv[0]['sb'] += str(argv[1]); res = argv[0]
            elif key == 'Ljava/lang/StringBuilder;->toString': res = argv[0]['sb']
            elif key == 'Lacquire;->lg': logs.append(argv[0]); res = None
            else: raise AssertionError('unmocked ' + key)
        else: raise AssertionError('opcode %#x at %d' % (op, pc))
        pc = nxt
    raise AssertionError('no return')


LOW, SPLIT, CAP = 'x96_gpulow235_off.txt', 'x96_gpusplit239_off.txt', 'x96_sabrecap240_off.txt'
ok = 0
for combo in itertools.product([0, 1], repeat=3):
    files = {f for f, on in zip((LOW, SPLIT, CAP), combo) if on}
    want = (0 if LOW in files else 1) | (0 if SPLIT in files else 2) | (0 if CAP in files else 4)
    calls, logs = run(files, 0, 0)
    assert calls == [want], (sorted(files), calls, want); ok += 1
    files_old = files | {'x96_gpulow235_on.txt', 'x96_gpusplit239_on.txt'}        # 343's opt-in files: ignored now
    assert run(files_old, 0, 0)[0] == [want], sorted(files_old); ok += 1
    print('files %-70s -> mode %d' % (', '.join(sorted(files)) or '(none)', want))
calls, logs = run(set(), -2, 1)
assert calls == [7] and logs == ['X96_235 GPU_PRIO hook rc=1 mode=7 (rc 1: GCam eglCreateContext -> EGL_CONTEXT_PRIORITY LOW; '
                                 '-2 GCam lib not loaded yet, retried; 0 off)'], logs; ok += 1
assert run(set(), 1, 1)[1] == []; ok += 1                                         # unchanged rc: no log line
print('PASS %d checks: default mode 7 (235 + 239 + 240), each *_off.txt clears its bit, old *_on.txt ignored' % ok)
