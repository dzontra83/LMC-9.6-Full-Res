#!/usr/bin/env python3
"""Host test for X96_240's GR1 component switches on Mesa llvmpipe with GCam's own Sabre GLSL (GLSL_DIR as for
test_x217gl.py; /tmp/libx217host.so = cc -O2 -DX96_HOSTTEST -shared -fPIC x217gl.c). Each x240_flags value must give a
program that compiles, with the expected parts rewritten and the expected defines."""
import sys, ctypes
G = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/glsl'
sys.path.insert(0, G)
from glh import *
lib = ctypes.CDLL('/tmp/libx217host.so'); lib.x217_rewrite.restype = ctypes.c_long
lib.x217_rewrite.argtypes = [ctypes.c_char_p, ctypes.c_ulonglong, ctypes.c_char_p, ctypes.c_ulonglong, ctypes.c_int, ctypes.POINTER(ctypes.c_int)]
f240 = ctypes.c_int.in_dll(lib, 'x240_flags')
def crw(src, flags):
    f240.value = flags; b = src.encode(); out = ctypes.create_string_buffer(len(b) + 40000); w = ctypes.c_int()
    m = lib.x217_rewrite(b, len(b), out, len(out), 0, ctypes.byref(w))
    return (out.raw[:m].decode() if m > 0 else src), w.value
hq = "#version 320 es\n" + blk('kExtensionTextureGather') + blk('kDefAndroid') + blk('kDefQuadBayer') + blk('kDefBayerRggb') + blk('kDefCopy16BitExtractedBayerTex') + blk('kTypePrecision') + blk('kUniformTexSize')
merge = hq + blk('kMergeUniforms') + blk('kMergeDefines') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kOutputMergeWeightGb') + blk('kFunctionMirrorUVs') + blk('kFunctionBayerInput') + blk('kMergeFunctions') + blk('kMergeEntryPoint')
guide = hq + blk('kGuideImageUniforms') + blk('kGuideImageDefines') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kOutputGaussCov') + blk('kFunctionMirrorUVs') + blk('kFunctionBayerInput') + blk('kGuideImageFunctions') + blk('kGuideImageEntryPoint')
ok = fails = 0
def check(d, c):
    global ok, fails
    print(('PASS ' if c else 'FAIL ') + d); ok += bool(c); fails += (not c)
for flags, gw, mw, defs, nodefs in ((0, 2, 1, [], ['X96_ALONG 1.0', 'X96_GLIN 0.0', 'X96_R 1']),
                                    (1, 0, 1, [], []), (2, 2, 0, [], []), (3, 0, 0, [], []),
                                    (4, 2, 1, ['#define X96_ALONG 1.0'], ['X96_GLIN 0.0']), (8, 2, 1, ['#define X96_GLIN 0.0', '#define X96_CLIN 0.0'], ['X96_ALONG 1.0']),
                                    (32, 2, 1, ['#define X96_R 1'], []), (4 | 8 | 32, 2, 1, ['#define X96_ALONG 1.0', '#define X96_GLIN 0.0', '#define X96_R 1'], []),
                                    (16, 2, 1, [], [])):
    g, w1 = crw(guide, flags); m, w2 = crw(merge, flags)
    program(g); program(m)
    check(f'flags {flags:2d}: guide what={w1} merge what={w2}, both compile', w1 == gw and (w2 & 1) == mw)
    check(f'flags {flags:2d}: merge defines {defs or "-"}', all(d in m for d in defs) and not any(d in m for d in nodefs))
    if mw == 0: check(f'flags {flags:2d}: merge program is GCam\'s (no 236 main edits)', 'x96_sh' not in m and 'X96Nat' not in m)
    if gw == 0: check(f'flags {flags:2d}: guide program is GCam\'s', 'X96Nat' not in g)
f240.value = 0
print(f'{ok} X96_240 GL checks PASS' if not fails else f'{fails} FAILED'); sys.exit(1 if fails else 0)
