"""java2smali.py against the JVM: T2.java (loops, switches, exceptions, inner classes, all number types, every way to double a value on the stack) is compiled, run by java, translated, written into a dex, read back and run by the phone model.
python3 javack.py SOME.dex      (needs javac and java; the dex only lends its frame)"""
import subprocess, sys, tempfile, types
from pathlib import Path
T = Path(__file__).resolve().parents[1]; sys.dont_write_bytecode = True; sys.path[:0] = [str(T)]
import java2smali, dex, tyck
from pysmali import PyDex


def model(R):
    """the phone model of rebuild/X96_467 with switches, the rest of a division of floats and -double"""
    s = (R / 'rebuild/X96_467/smalivm.py').read_text(); a = "                if op.startswith('goto'): pc = L[a[0]]; continue\n"; assert s.count(a) == 1
    s = s.replace(a, a + "                if op.endswith('-switch'): pc = switch(s, D[a[1]], r[a[0]], L, pc); continue\n")
    a = "        if op in ('neg-int', 'neg-long'): r[a[0]] = -r[a[1]]; return\n"; assert s.count(a) == 1; s = s.replace(a, "        if op in ('neg-int', 'neg-long'): r[a[0]] = (s32 if op == 'neg-int' else s64)(-r[a[1]]); return\n        if op == 'neg-double': r[a[0]] = d2b(-b2d(r[a[1]])); return\n")
    a = "'div': lambda: x / y if y else float('inf')}[o]()"; assert s.count(a) == 1; s = s.replace(a, "'div': lambda: x / y if y else float('nan') if x == 0 or x != x else math.copysign(float('inf'), x), 'rem': lambda: math.fmod(x, y)}[o]()")
    m = types.ModuleType('smalivm_'); m.__file__ = 'smalivm'; exec(compile('import math\n' + s, 'smalivm', 'exec'), m.__dict__)
    def switch(vm, d, v, L, pc):
        if d[0].startswith('.packed'): k = vm.lit(d[0].split()[1]); return L[d[1 + v - k]] if 0 <= v - k < len(d) - 1 else pc + 1
        for l in d[1:]:
            a, b = l.split(' -> ')
            if vm.lit(a) == v: return L[b]
        return pc + 1
    m.switch = switch; old = m.VM.excisa; m.VM.excisa = lambda vm, o, t: old(vm, o, t) or t == 'Ljava/lang/RuntimeException;' and o.cls in ('Ljava/lang/%s;' % n for n in ('ArithmeticException', 'IllegalStateException', 'NullPointerException')); return m


def build(files, parent, out):
    """class files -> new classes in the parent dex -> the register check, and the classes as they read back"""
    D = PyDex(parent); names = []
    for f in files: n, t = java2smali.smali(Path(f).read_bytes()); D.new(t); names.append(n)
    b = D.write(); p = Path(out) / 'x.dex'; p.write_bytes(b); d = dex.Dex(str(p)); d.b = b; d.static = tyck.static_map(d); c = tyck.Checker(d); bad = [str(e) for m in d.code if d.mname(m).split(';')[0] + ';' in names for e in c.check(m)]
    N = PyDex(b); q = Path(out) / 'smali'; q.mkdir(exist_ok=True)
    for n in names: (q / (n[1:-1].replace('/', '_') + '.smali')).write_text(N.text(n, True))
    return bad, q


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['javac', '--release', '8', '-XDstringConcat=inline', '-g:none', '-nowarn', '-Xlint:none', '-d', t, str(Path(__file__).with_name('T2.java'))], check=True, capture_output=True); w = subprocess.run(['java', '-cp', t, 'T2'], check=True, capture_output=True, text=True).stdout.strip()
        bad, q = build(sorted(Path(t).glob('*.class')), Path(sys.argv[1]).read_bytes(), t); M = model(T.parents[1])
        class V(M.VM):
            def android(s, c, name, params, ret, v, sig):
                if name == 'requireNonNull': return s.nn(v[0])
                if name != '<init>': raise NotImplementedError(c + '.' + name + sig)
        v = V(q)
        if 'LT2;-><clinit>()V' in v.m: v.call('LT2;-><clinit>()V')
        g = v.call('LT2;->all()J'); print('java', w, '| translated', g, '| register check', bad or 'nothing'); sys.exit(str(g) != w or bool(bad))
