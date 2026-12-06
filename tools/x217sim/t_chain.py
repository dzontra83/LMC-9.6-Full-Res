from hx import *
import itertools
gsrc=hdr+blk('kGuideImageUniforms')+blk('kGuideImageDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputGaussCov')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kGuideImageFunctions')+blk('kGuideImageEntryPoint')
gn=program(gsrc); s,w=crw(gsrc); assert w==2; go=program(s)
msrc=hdr+blk('kMergeUniforms')+blk('kMergeDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputMergeWeightGb')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kMergeFunctions')+blk('kMergeEntryPoint')
mn=program(msrc); s,w=crw(msrc,0); mo=program(s)
# real dark RAW (GR1 ours dump 14:35:11): flat wall crop in sensor coords
a=np.fromfile('/home/claude/data/z3/X96RAW_160134481950989_id3_8192x6144_rs16384_q1_m3.raw16','<u2').reshape(6144,8192)
y0,x0=int(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 2400, int(__import__('sys').argv[2]) if len(__import__('sys').argv)>2 else 3600
W,H=512,384; raw=a[y0:y0+H,x0:x0+W].copy()   # non-square, multiple of 4 offset
print('crop mean',raw.mean(),'sd',raw.std())
wbR,wbB=1.446,2.849
g=np.array([wbR,1,1,wbB])/(1023-64); blk_=-64*g
lut=np.zeros((2,256,4),np.float32)   # noise LUT: row1 y = variance of averaged greens vs luma
lum=np.linspace(0,1,256); var_single=(0.6+ 0.0)*lum/(1023-64)*1600/100*0+ (4.2/(1023-64))**2  # measured sd ~4.2 DN at this level
lut[1,:,1]=var_single/2; lut[0,:,0]=np.sqrt(var_single)
NT=tex_f32(lut,nearest=False)
et=tex_f32(extract(raw)); rej=tex_f32(np.ones((H//2,W//2),np.float32)); flw=tex_f32(np.zeros((H//2,W//2,2),np.float32))
def stats(o,b=12):
    o=o[b:-b,b:-b]; r=o-o.mean(); v=r.var(); return (r[:,1:]*r[:,:-1]).mean()/v,(r[1:]*r[:-1]).mean()/v
for (base,shr,st,blur,clip,tr) in [(1.0,2.0,0.5,0.7,0.0005,200.0),(1.2,2.5,0.4,0.9,0.002,50.0),(0.8,1.6,0.6,0.6,0.0002,500.0),(1.0,2.0,0.5,0.7,0.01,10.0)]:
    GU={'tex_size':(W//2,H//2,2/W,2/H),'black_levels_times_gains':tuple(blk_),'gains':tuple(g),'frame_border_padded':(0,0,1,1),'green_clipping_point':0.99,
        'covariance_parameters1':(shr,st,clip,base),'covariance_parameters2':(blur,tr,0,0),'force_reference_color_rgb':(0,0,0,0),'noise_texture_scale_bias':(1,0.5,0,0.25),
        'cov_range_rg_factors':(0,1/8.0,0,1/8.0),'cov_range_b_factor':(0.5,1/8.0)}
    MU={'tex_size':(W//2,H//2,2/W,2/H),'frame_info':(0,0,1,0),'flow_scale_offset':(1,1,0,0),'black_levels_times_gains':tuple(blk_),'gains':tuple(g),
        'frame_border_padded':(0,0,1,1),'cov_range_rg':(0,8.0,0,8.0),'cov_range_b':(-4.0,8.0)}
    out=[]
    for gnm,gp in (('Gnat',gn),('Gours',go)):
        col,cov=render(gp,W//2,H//2,{'bayer_texture':et,'noise_estimates_texture':NT},GU,nout=2)
        ct=tex_f32(cov,nearest=False)
        C=cov[8:-8,8:-8]; cu=C[...,:2]*8; cz=C[...,2]*8-4
        for mnm,mp in (('Mnat',mn),('Mours',mo)):
            c,wgb=render(mp,W,H,{'bayer_texture':et,'flow_texture':flw,'kernel_covariance_texture':ct,'rejection_texture':rej},MU,nout=2)
            o=c[...,1]/wgb[...,0]; h,v=stats(o)
            out.append(f'{gnm}+{mnm}: h {h:+.2f} v {v:+.2f}')
        out.append(f'[{gnm} cov xx {cu[...,0].mean():.2f} yy {cu[...,1].mean():.2f} xy {cz.mean():+.2f} | xx/yy p10/50/90 {np.percentile(cu[...,0]/cu[...,1],[10,50,90]).round(2)}]')
    print((base,shr,st,blur,clip,tr)); print('   '+'\n   '.join(out))
