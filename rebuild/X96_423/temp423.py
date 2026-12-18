"""X96_423 = 422 + cleanup of fixes made obsolete by the 2026-12-18 measurements (docs/X96_DCG_FINDINGS.md,
docs/X96_423_CLEANUP.md). No bytecode is deleted: each feature is pinned to its 'off' state, so the 422 code paths
that remain are exactly the ones already tested with the corresponding off / absent marker files.

1) flag154 (the marker reader, cached per process) @48, before the cache lookup:
   forced TRUE  (feature off):  x96_hlclip382_off, x96_hlrgb382_off   (382 highlight clip + pink check)
                                x96_smart400_off                      (400 Smart AF diagnostic)
                                x96_teleiso367_off, x96_telenoise367_off (367 tele HDR+e ISO 800 cap, noise x0.75)
   forced FALSE (opt-in never): x96_ray212_on, x96_tele_gain_on206, x96_hdrenoise243_on, x96_noiseiso267_on,
                                x96_long314_on, x96_wd324_on, x96_hlev332_on, x96_lamp333_on,
                                x96_dcgstretch374_on, x96_rawprobe390_on
2) LX96V;->pv 350 / 379 DCG low-light Sabre brightness: per-lens step 4 / 12 / 8 -> 0, i.e. +0/16 on every lens.
Kept on purpose: 209 (moves tele / main ISO into a longer shutter at the same exposure: more light, not a wrong
premise in effect), everything in docs/X96_423_CLEANUP.md 'keep'. Already absent from the code: 154 noise cut,
361 (superseded by 362/363), 390 / 391 (hard-wired off), 403.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
STR = 'Ljava/lang/String;'
FORCE_ON = ['x96_hlclip382_off.txt', 'x96_hlrgb382_off.txt', 'x96_smart400_off.txt',
            'x96_teleiso367_off.txt', 'x96_telenoise367_off.txt']
FORCE_OFF = ['x96_ray212_on.txt', 'x96_tele_gain_on206.txt', 'x96_hdrenoise243_on.txt', 'x96_noiseiso267_on.txt',
             'x96_long314_on.txt', 'x96_wd324_on.txt', 'x96_hlev332_on.txt', 'x96_lamp333_on.txt',
             'x96_dcgstretch374_on.txt', 'x96_rawprobe390_on.txt']
LON = '|' + '|'.join(FORCE_ON) + '|'
LOFF = '|' + '|'.join(FORCE_OFF) + '|'
NEW = [LON, LOFF, '|']


def ins_flag():
    a = A()
    a.cs(1, '|'); a.call(STR, 'concat', 1, 1, 4)          # v1 = "|" + name
    a.cs(2, '|'); a.call(STR, 'concat', 1, 1, 2)          # v1 = "|" + name + "|"
    a.cs(2, LON); a.call(STR, 'contains', 3, 2, 1, kind=0); a.ifz(3, 'a')
    a.c(3, 1); a.e(0x0f | 3 << 8)                          # return true (feature pinned off)
    a.label('a')
    a.cs(2, LOFF); a.call(STR, 'contains', 3, 2, 1, kind=0); a.ifz(3, 'b')
    a.c(3, 0); a.e(0x0f | 3 << 8)                          # return false (opt-in never on)
    a.label('b')
    return a


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_422' in x]
    new = old + '; X96_423 cleanup: 382 / 400 / 367 / 350-379 off, dead opt-ins 206 212 243 267 314 324 332 333 374 390 pinned off'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    flag = method('Lacquire;', 'flag154'); pv = method('LX96V;', 'pv')
    p.IN = {flag: {48: ins_flag()}}
    p.REPL = {pv: {974: [0x0312], 983: [0x0313, 0], 1014: [0x0313, 0]}}   # const v3, 0 (350 / 379 step)
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {flag, pv}, (old, new)
