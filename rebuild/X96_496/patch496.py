"""X96_496
patch_tbin(bytes): libtbin.so, rgb_run (the last step on GCam's final RGB, X96_122): with bit 9 of the strength it leaves its highlight stretch out and only tells p99.9. Eight instructions, same place, same length;
                   without the bit every instruction that counts is the old one
patch5(dir):       classes5 as smali
  highlights       acquire.rg calls X96Soft496.y / h in place of TemporalBinning$N.y / h
  darkening        acquire.hl469: before all regular frames are made as dark as GCam's own dark frame, X96Dark483.few is asked; X96Dark483 is the new version
  start line"""
import re, shutil, struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
TBIN, SOFT = 'lib/arm64-v8a/libtbin.so', 'lib/arm64-v8a/libx96soft496.so'
AT, SHIFT = 0x28174, 0x4000                                                                     # address of the first instruction in question; file offset = address - SHIFT
OLD = {0x28174: 0x540000e8, 0x28188: 0x2a1f03ec, 0x2818c: 0x14000004, 0x28190: 0x5103c188, 0x28194: 0x3101651f, 0x28198: 0x54000088, 0x2819c: 0x52807d08, 0x281a0: 0x1b087d88, 0x281a4: 0x1400006f, 0x281a8: 0x51026188}


def bcond(a, b, c): return 0x54000000 | ((b - a) >> 2 & 0x7ffff) << 5 | c
NEW = {0x28174: bcond(0x28174, 0x2818c, 8),                                                       # b.hi found
       0x28188: 0x14000000 | (0x281a0 - 0x28188) >> 2,                                            # b tell            (nothing found: w12 is 0 here)
       0x2818c: 0xb9400000 | (0xa18 >> 2) << 10 | 31 << 5 | 8,                                    # found: ldr w8, [sp, #0xa18]     the strength as it was handed over (sp is 0xa10 lower than on the way in)
       0x28190: 0x37000000 | 9 << 19 | ((0x281a0 - 0x28190) >> 2) << 5 | 8,                       # tbnz w8, #9, tell
       0x28194: 0x51026188,                                                                       # sub w8, w12, #152
       0x28198: 0x7101611f,                                                                       # cmp w8, #88       (p = 152 to 239)
       0x2819c: bcond(0x2819c, 0x281a8, 3),                                                       # b.lo stretch
       0x281a0: 0x4b0d03e8}                                                                       # tell: neg w8, w13  (w13 is -1000 p)


def patch_tbin(b):
    b = bytearray(b)
    for a, v in OLD.items(): got = struct.unpack_from('<I', b, a - SHIFT)[0]; assert got == v, '%x: %08x' % (a, got)
    for a, v in NEW.items(): struct.pack_into('<I', b, a - SHIFT, v)
    return bytes(b)


TAG = 'X96_495 LUT gets into every saved photo'
NOTE = 'X96_496 highlights with a soft end (as in 495: x96_soft496_off.txt), frames made darker for lamps only when at least 500 of a million places are blown (as in 495: x96_few496_off.txt); '
N, S = 'LTemporalBinning$N;->', 'LX96Soft496;->'
FULL = '''    :cond_2
    const/4 v9, 0x2

    new-array v13, v9, [J
'''
ASK = '''    :cond_2
    invoke-static/range {p0 .. p2}, LX96Dark483;->few(JI)Z

    move-result v9

    if-nez v9, :cond_3

'''


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_496' not in a.t
    a.sub('invoke-static/range {v3 .. v11}, %sy(JIIIIIII)I' % N, 'invoke-static/range {v3 .. v11}, %sy(JIIIIIII)I' % S, 'rg')
    a.sub('invoke-static {}, %sh()I' % N, 'invoke-static {}, %sh()I' % S, 'rg')
    a.sub(FULL, ASK + FULL.split('\n', 1)[1], 'hl469'); a.sub(TAG, NOTE + TAG); a.save()
    s = {q.name: q for q in (HERE / 'smali').glob('*.smali')}; assert sorted(s) == ['X96Dark483.smali', 'X96Soft496.smali'] and (d / 'X96Dark483.smali').exists() and not (d / 'X96Soft496.smali').exists()
    for k, q in s.items(): shutil.copy(q, d / k)
