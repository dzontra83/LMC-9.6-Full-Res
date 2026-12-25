"""GCam's whole merge program (its own text, taken from its library at run time) after the insertion code of libx96cfa187 (x217gl.c built for this machine), old against new shader, on Mesa.
python3 full474.py libgcastartup.so libold.so libnew.so"""
import ctypes, re, sys, subprocess, tempfile, os
b = open(sys.argv[1], 'rb').read(); B = {}
for m in re.finditer(rb'// RELOAD_BEGIN (\w+)', b):
    i = b.rfind(b'\0', 0, m.start()) + 1; B.setdefault(m[1].decode(), b[i:b.find(b'\0', m.start())].decode('latin1'))
def rewrite(lib, s, flags):
    ctypes.c_int.in_dll(lib, 'x240_flags').value = flags; lib.x217_rewrite.restype = ctypes.c_long; lib.x217_rewrite.argtypes = [ctypes.c_char_p, ctypes.c_ulonglong, ctypes.c_char_p, ctypes.c_ulonglong, ctypes.c_int, ctypes.POINTER(ctypes.c_int)]
    s = s.encode(); o = ctypes.create_string_buffer(len(s) + 30000); w = ctypes.c_int(); n = lib.x217_rewrite(s, len(s), o, len(o), 0, ctypes.byref(w)); st = (ctypes.c_int * 32).in_dll(lib, 'x217_st'); assert n > 0 and w.value == 1 and st[24] == 15, (n, w.value, st[24]); return o.raw[:n].decode()
O, N = (ctypes.CDLL(os.path.abspath(x)) for x in sys.argv[2:4]); bad = 0
with tempfile.TemporaryDirectory() as t:
    here = os.path.dirname(os.path.abspath(__file__)); subprocess.run(['cc', '-O2', '-w', here + '/full474.c', '-lEGL', '-lGLESv2', '-lm', '-o', t + '/f'], check=True)
    for by in 'Rggb', 'Bggr', 'Grbg', 'Gbrg':
        s = '#version 320 es\n' + ''.join(B[k] for k in ('kExtensionTextureGather', 'kTypePrecision', 'kDefAndroid', 'kDefQuadBayer', 'kDefBayer' + by, 'kDefCopy16BitExtractedBayerTex', 'kDefSqrtColorSpace') if k in B) + ''.join(
            B[k] for k in ('kUniformTexSize', 'kMergeUniforms', 'kMergeDefines', 'kVaryingTexCoord', 'kOutputFragColor', 'kOutputMergeWeightGb', 'kFunctionMirrorUVs', 'kFunctionBayerInput', 'kMergeFunctions', 'kMergeEntryPoint'))
        for flags, what in (0, 'normal'), (4, 'no stretch'), (8, 'no colour fit'), (32, 'old kernel (off file)'):
            a, n = rewrite(O, s, flags & ~32), rewrite(N, s, flags); assert ('#define X96_O 1' in n) == (flags == 32)
            open(t + '/a', 'w').write(a); open(t + '/b', 'w').write(n); r = subprocess.run([t + '/f', t + '/a', t + '/b'], capture_output=True, text=True); bad += r.returncode != 0; print(by.upper(), what + ':', (r.stdout + r.stderr).strip()[:420])
print('WRONG' if bad else 'ALL OK'); sys.exit(bad != 0)
