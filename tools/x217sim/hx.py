import sys, os, ctypes, numpy as np
os.environ.setdefault('X217_GCAM','/home/claude/msl/glsl')   # GCam blocks extracted locally, never committed
sys.path.insert(0,'/home/claude/lmc-9.6-full-res/rebuild/X96_244/tools/x217')
from glh import *
lib=ctypes.CDLL('/tmp/libx217host.so')
lib.x217_rewrite.restype=ctypes.c_long
lib.x217_rewrite.argtypes=[ctypes.c_char_p,ctypes.c_ulonglong,ctypes.c_char_p,ctypes.c_ulonglong,ctypes.c_int,ctypes.POINTER(ctypes.c_int)]
fl=ctypes.c_int.in_dll(lib,'x236_flags')
def crw(src, flags=0):
    fl.value=flags; b=src.encode(); out=ctypes.create_string_buffer(len(b)+40000); w=ctypes.c_int()
    m=lib.x217_rewrite(b,len(b),out,len(out),0,ctypes.byref(w)); return (out.raw[:m].decode() if m>0 else src), w.value
hdr="#version 320 es\n"+blk('kExtensionTextureGather')+blk('kDefAndroid')+blk('kDefQuadBayer')+blk('kDefBayerRggb')+blk('kDefSqrtColorSpace')+blk('kDefCopy16BitExtractedBayerTex')+blk('kTypePrecision')+blk('kUniformTexSize')
EXT=program(hdr+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
def extract(raw, crop=(0,0)):
    H,W=raw.shape
    e,=render(EXT,W//2,H//2,{'bayer_texture':tex_u16(raw)},{'tex_size':(W,H,1/W,1/H),'crop_offset':crop})
    return e
