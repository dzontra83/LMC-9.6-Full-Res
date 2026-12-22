"""X96_448b stage 2 (classes5 on stage 1): same as X96_448 on 447b: X96_339 (DCG night ZSL 2 -> 6 fresh frames) off on tele (5) and 200 mm (9).
Two GcamCapture crashes on 2026-12-21 (08:31, 12:51), both tele DCG night ZSL with 339's 6 frames: GCam's
MeasureMeanSignalLevelNormalized read / wrote past the end of a released RAW frame buffer (SEGV_ACCERR, "possible
buffer overflow accessing after secondary allocation").
acquire.apply, at 339's decision (just before `const/4 v3, 6`; v1 = System properties, v2 = X96ID, v10 = log line):
- Download/x96_dcgzsl339_off.txt -> 339 off on every lens (log ' -> X96_448: 339 off (x96_dcgzsl339_off.txt)').
- X96ID '5' or '9' -> GCam's own frame count unless Download/x96_tele339_on.txt
  (log ' -> X96_448 tele / 200 mm: GCam's frames, 339 off (on: x96_tele339_on.txt)').
- Main and UW unchanged (6)."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops

p.INS = False
AC = 'Lacquire;'
SB = 'Ljava/lang/StringBuilder;'
OFF = 'x96_dcgzsl339_off.txt'
ON = 'x96_tele339_on.txt'
LOFF = ' -> X96_448: 339 off (x96_dcgzsl339_off.txt)'
LTELE = " -> X96_448 tele / 200 mm: GCam's frames, 339 off (on: x96_tele339_on.txt)"
NEWS = [OFF, ON, LOFF, LTELE, '5', '9']


def app(a, text):
    a.cs(0, text)
    a.call(SB, 'append', None, 10, 0, sig='(Ljava/lang/String;)' + SB)


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_448b' in old and '339 off on tele' not in old, old
    new = old + '; X96_448 339 off on tele / 200 mm (on: x96_tele339_on.txt; all off: x96_dcgzsl339_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply')
    ao = ops(ap)
    (lg,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == ' -> X96_339 DCG night ZSL: ']
    at = lg - 5
    assert ao[at][0] == 0x6312, hex(ao[at][0])                      # const/4 v3, 6
    assert ao[lg - 4][0] & 255 == 0x71                              # Integer.valueOf
    ret = lg + 8                                                     # StringBuilder.toString -> log -> return v14
    assert ao[ret][0] & 255 == 0x6e and d.methods[ao[ret][1]][1] == 'toString', ret
    (iso,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == 'X96DCG339' and pc < at]
    assert ao[iso - 8][0] & 255 == 0x1a and d.strings[ao[iso - 8][1]] == 'X96ID'
    a = A()
    a.cs(0, OFF); a.stat(AC, 'flag154', 0, 0, kind=0)
    a.ifz(0, 'alloff', 0x39)
    a.cs(4, '5'); a.call('Ljava/lang/Object;', 'equals', 4, 4, 2, kind=0)
    a.ifz(4, 'tele', 0x39)
    a.cs(4, '9'); a.call('Ljava/lang/Object;', 'equals', 4, 4, 2, kind=0)
    a.ifz(4, 'cont')
    a.label('tele')
    a.cs(4, ON); a.stat(AC, 'flag154', 4, 4, kind=0)
    a.ifz(4, 'cont', 0x39)
    app(a, LTELE)
    a.go(ret)
    a.label('alloff')
    app(a, LOFF)
    a.go(ret)
    a.label('cont')
    p.IN = {ap: {at: a}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
