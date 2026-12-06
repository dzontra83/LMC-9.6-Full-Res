from hx import *
gmain='''
void main() {
  vec2 tc_mirror = MirrorUVs(tex_coord);
  float green_0_values[9]; float green_1_values[9];
  for (int y = -1; y <= 1; y += 1) {
    vec4 rggb_values[3];
    GetThreeBayerQuadFromExtractedBayer(tc_mirror + vec2(0.0, tex_size.w * float(y)), rggb_values);
    for (int x = -1; x <= 1; x += 1) { vec4 rggb = rggb_values[x+1];
      green_0_values[(y + 1) * 3 + x + 1] = rggb.y; green_1_values[(y + 1) * 3 + x + 1] = rggb.z; } }
  o_frag_color = RotateStructureTensor(ComputeStructureTensorFromGreen(green_0_values, green_1_values));
}
'''
gsrc=hdr+blk('kGuideImageUniforms')+blk('kGuideImageDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kGuideImageFunctions')+gmain
nat=program(gsrc); s,w=crw(gsrc); assert w==2,w; ours=program(s)
W=H=512; rng=np.random.default_rng(0)
raw=np.round(500+rng.normal(0,10,(H,W))).astype(np.uint16)
U_={'tex_size':(W//2,H//2,2/W,2/H),'black_levels_times_gains':(0,0,0,0),'gains':(1,1,1,1),'frame_border_padded':(0,0,1,1)}
for crop in ((0,0),(2,0),(0,2),(1,0)):
    et=tex_f32(extract(raw,crop))
    for nm,p in (('native',nat),('ours',ours)):
        o,=render(p,W//2,H//2,{'bayer_texture':et},U_); s=o[8:-8,8:-8]
        print(f'crop {crop} {nm:6s}: rotated tensor mean xx {s[...,0].mean():7.2f} yy {s[...,1].mean():7.2f} xy {s[...,2].mean():+6.2f} | w {s[...,3].mean():.3f} | xx/yy {s[...,0].mean()/s[...,1].mean():.2f}')
