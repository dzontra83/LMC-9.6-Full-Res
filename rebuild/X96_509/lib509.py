#!/usr/bin/env python3
"""python3 lib509.py libgcastartup.so: what X96_509 relies on in GCam's library (needs capstone). The library he uses (J0qZ96x) is this one with 1119 other bytes; 0x32af8a4 is one of the places: "mov w8, #1" there, "Bento always on" """
import struct, sys
from capstone import *
b = open(sys.argv[1], 'rb').read(); S = [struct.unpack_from('<IIQQQQQQ', b, struct.unpack_from('<Q', b, 32)[0] + 56 * i) for i in range(struct.unpack_from('<H', b, 56)[0])]; md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
off = lambda a: next(o + a - v for t, f, o, v, p, n, m, al in S if t == 1 and v <= a < v + n); at = lambda a, n=1: [('%s %s' % (i.mnemonic, i.op_str)).strip() for i in md.disasm(b[off(a):off(a) + 4 * n], a)]
dyn = next(x for x in S if x[0] == 2); D = dict(reversed([struct.unpack_from('<QQ', b, dyn[2] + 16 * i) for i in range(dyn[5] // 16)])); sym, st = off(D[6]), off(D[5]); J = {}
for i in range((D[0x6ffffff0] - D[6]) // 24):
    n, info, oth, shn, val, sz = struct.unpack_from('<IBBHQQ', b, sym + 24 * i)
    if shn and val: s = b[st + n:b.index(b'\0', st + n)]; J[s.decode('latin1').split('GcamModuleJNI_')[-1]] = val
bad = 0


def ok(what, x, y): global bad; bad += x != y; print('ok    ' if x == y else 'WRONG ', what, x if x == y else '%s, not %s' % (x, y))


P = 'ShotParams_1'
ok('bento_enabled_set: byte 0x1e2 of the settings of a photo', at(J[P + 'bento_1enabled_1set'], 5), ['cbz x2, #0x32af8ac', 'tst w4, #0xff', 'cset w8, ne', 'strb w8, [x2, #0x1e2]', 'ret'])
ok('bento_use_separable_merge_set: the byte behind it, 0x1e3 (address - 1: 0x1e2)', at(J[P + 'bento_1use_1separable_1merge_1set'], 5), ['cbz x2, #0x32af8c8', 'tst w4, #0xff', 'cset w8, ne', 'strb w8, [x2, #0x1e3]', 'ret'])
ok('cyclops_use_psl_for_base_frame_get: the byte before it, 0x1e1 (address + 1: 0x1e2)', at(J[P + 'cyclops_1use_1psl_1for_1base_1frame_1get'], 2), ['ldrb w0, [x2, #0x1e1]', 'ret'])
ok('bento_force_apply_set: 0x1e4', at(J[P + 'bento_1force_1apply_1set'], 4)[-1], 'strb w8, [x2, #0x1e4]'); ok('merge_method_override_set: 0x140', at(J[P + 'merge_1method_1override_1set'], 2)[1], 'str w4, [x2, #0x140]')
ok('StartShotCapture: the options of the dark frame are only made when 0x1e2 is set (x25 = settings + 0x100)', at(0x32cbca0, 2), ['ldrb w8, [x25, #0xe2]', 'cbz w8, #0x32cbdc4'])
ok('MergeShot: asks the same byte again (settings at 0x770 of a shot)', at(0x32e4314)[0], 'ldrb w8, [x8, #0x952]')
ok('merge 3: without the dark frame it goes around the step that finds blown tiles', at(0x348f41c, 3)[::2], ['bl #0x3bf2650', 'tbz w0, #0, #0x348f550'])
ok('   that step reads frames of 10 bits only', at(0x348f7a0) + at(0x348f7b0), ['mov w1, #0xa', 'bl #0x363a7a8'])
ok('   the merge itself has a kernel for 10, 12 and 16 bits', at(0x3626944) + at(0x3626954) + at(0x3626964) + at(0x362696c), ['cmp w21, #0xc', 'csel x8, x9, x8, eq', 'cmp w21, #0xa', 'csel x8, x10, x8, eq'])
ok('LMC\'s fix for 16 bits writes here (own bytes: the width it was made for)', at(0x34974dc) + at(0x3497c10), ['ldr w8, [x19, #8]'] * 2)
print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)
