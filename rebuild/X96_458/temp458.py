"""X96_458 (classes5 on X96_455; 456 / 457 dropped): 200 mm ZSL night shutter back to 1/15 s, no noise-model scaling.

1. 456 / 457 blamed a frozen vivo noise profile for the tele. LMC's own code (classes4 NoiseMODELer.getISONoiseModel /
   BuildNoisePairs) shows the profile comes from LMC's table (model 119) at
     eff ISO = 50 + (min(frame ISO, pref_nm_iso_max_value) - 50) * pref_nm_coeff
   and only the 85 mm has a limit in the XML (pref_nm_iso_max_value_3 = 800). Computed with coefficient 0.5: main ISO 1600
   S 5.80e-3 / O 4.36e-5 (logged 5.8e-3 / 4.4e-5), 85 mm at any ISO >= 800 S 2.94e-3 / O 1.34e-5 (logged 2.9e-3 / 1.3e-5).
   So the fix is the XML value 0, and 457 told GCam 4x S / 16x O too much noise on the 200 mm, which has no limit.
   -> built on 455 (without the 456 / 457 code); needs pref_nm_iso_max_value_3 = 0.
2. X96_452 raised the 421b shutter cap to 1/8 s on X96ID 5 and 9. Only an 85 mm scene justified it; the 200 mm
   (X96ID 9, teleconverter) goes back to 1/15 s, the 85 mm keeps 1/8 s. At balET254 / balISO254 pc 41 v0 = props,
   v1 = X96ID, v2 free, v6:7 = shutter cap. Off (1/8 s on the 200 mm again): x96_tc458_off.txt."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
OFF = 'x96_tc458_off.txt'
CAP = 125000000; OLD = 66666667


def tc():                                                 # at pc 41, before 452's off-switch check
    a = A()
    a.cs(2, '9'); a.call(OBJ, 'equals', 2, 2, 1, kind=0); a.ifz(2, 'k')
    a.skip_if_off(OFF, 'k', tmp=2)
    a.e(0x0617, OLD & 0xffff, OLD >> 16)                  # const-wide/32 v6, 66.7 ms
    a.label('k')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_455' in old and all(b not in old for b in ('X96_456', 'X96_457', 'X96_458')), old
    new = old + '; X96_458 200 mm ZSL night shutter max 1/15 s (off: x96_tc458_off.txt), 456 / 457 noise scaling dropped (set LMC noise model ISO max 0 on the 85 mm)'
    p.strings = sorted(set(d.strings + [new, OFF]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    ms = set()
    for nm in ('balET254', 'balISO254'):
        m = method(AC, nm); o = ops(m)
        assert o[38] == [0x0617, CAP & 0xffff, CAP >> 16], (nm, o[38])
        assert o[41][0] & 255 == 0x1a and d.strings[o[41][1]] == 'x96_tele452_off.txt', (nm, o[41])
        assert o[49] == [0x0617, OLD & 0xffff, OLD >> 16], (nm, o[49])
        p.IN[m] = {41: tc()}
        ms.add(m)
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), ms, (old, new)
