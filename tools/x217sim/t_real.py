from hx import *
import sys
gsrc=hdr+blk('kGuideImageUniforms')+blk('kGuideImageDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputGaussCov')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kGuideImageFunctions')+blk('kGuideImageEntryPoint')
gn=program(gsrc); s,w=crw(gsrc); assert w==2; go=program(s)
msrc=hdr+blk('kMergeUniforms')+blk('kMergeDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputMergeWeightGb')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kMergeFunctions')+blk('kMergeEntryPoint')
mn=program(msrc); s,w=crw(msrc,0); mo=program(s)
a=np.fromfile('/home/claude/data/z4/X96RAW_164149983311464_id3_8192x6144_rs16384_q1_m3.raw16','<u2').reshape(6144,8192)
# flattest 512x384 window (sensor coords, multiple of 4)
from scipy.ndimage import uniform_filter
W,H=512,384
if len(sys.argv)>2: y0,x0=int(sys.argv[1]),int(sys.argv[2])
else:
    g=a[::16,::16].astype(np.float32); lv=uniform_filter((g-uniform_filter(g,3))**2,(H//16,W//16)); mv=uniform_filter(g,(H//16,W//16))
    sc=lv/np.maximum(mv-60,1); sc[:20,:]=1e9; sc[-20:,:]=1e9; sc[:,:20]=1e9; sc[:,-20:]=1e9; sc[mv<90]=1e9
    iy,ix=np.unravel_index(np.argmin(sc),sc.shape); y0=(iy*16-H//2)//4*4; x0=(ix*16-W//2)//4*4
raw=a[y0:y0+H,x0:x0+W].copy(); print('window',y0,x0,'mean',raw.mean(),'sd',raw.std())
G=(0.00166,0.001043,0.001043,0.002484); B=(-0.10623,-0.066736,-0.066736,-0.158955)
lut=np.zeros((2,10,4),np.float32); Lx=(np.arange(10)+0.5)/10
lut[1,:,1]=(3e-6+3.2e-4*np.clip((Lx-0.05)/0.9,0,1))/2      # y channel: variance of averaged greens (u = 0.9 l + 0.05)
lut[0,:,0]=np.sqrt(2*lut[1,:,1])
NT=tex_f32(lut,nearest=False)
GU={'tex_size':(W//2,H//2,2/W,2/H),'covariance_parameters1':(4.54545,1.0101,-31,3.0303),'covariance_parameters2':(0.721501,44.4723,0,0),
    'cov_range_rg_factors':(-0.015019,0.040904,-0.014296,0.038934),'cov_range_b_factor':(0.498181,0.071418),'noise_texture_scale_bias':(0.9,0.5,0.05,0.25),
    'frame_border_padded':(0,0,1,1),'gains':G,'black_levels_times_gains':B,'green_clipping_point':1e30,'force_reference_color_rgb':(1,0,0,0)}
MU={'tex_size':(W//2,H//2,2/W,2/H),'frame_info':(0,0,1,1),'flow_scale_offset':(1,1,0,0),'cov_range_rg':(0.367188,24.4477,0.367188,25.6845),'cov_range_b':(-6.97557,14.0021),
    'frame_border_padded':(0,0,1,1),'gains':G,'black_levels_times_gains':B}
et=tex_f32(extract(raw)); rej=tex_f32(np.ones((H//2,W//2),np.float32)); flw=tex_f32(np.zeros((H//2,W//2,2),np.float32))
def q10(c): return np.round(np.clip(c,0,1)*1023)/1023      # RGB10_A2 covariance texture
def stats(o,b=12):
    o=o[b:-b,b:-b]; r=o-o.mean(); v=r.var(); return (r[:,1:]*r[:,:-1]).mean()/v,(r[1:]*r[:-1]).mean()/v,np.sqrt(v)
for gnm,gp in (('Gnative',gn),('Gours',go)):
    col,cov=render(gp,W//2,H//2,{'bayer_texture':et,'noise_estimates_texture':NT},GU,nout=2)
    c=q10(cov[...,:3]); 
    xx=c[...,0]*24.4477+0.367188; yy=c[...,1]*25.6845+0.367188; xy=c[...,2]*14.0021-6.97557
    C=c[8:-8,8:-8]; X=xx[8:-8,8:-8]; Y=yy[8:-8,8:-8]; Z=xy[8:-8,8:-8]
    print(f'{gnm}: precision xx mean {X.mean():.2f} yy {Y.mean():.2f} xy {Z.mean():+.3f} | P(xx>yy) {np.mean(X>Y+1e-3):.2f} P(yy>xx) {np.mean(Y>X+1e-3):.2f} | xx/yy median {np.median(X/Y):.2f}')
    ct=tex_f32(np.concatenate([c,np.zeros_like(c[...,:1])],-1),nearest=False)
    for mnm,mp in (('Mnative',mn),('Mours',mo)):
        o,wgb=render(mp,W,H,{'bayer_texture':et,'flow_texture':flw,'kernel_covariance_texture':ct,'rejection_texture':rej},MU,nout=2)
        h,v,sd=stats(o[...,1]/wgb[...,0]); print(f'   {gnm}+{mnm}: G corr h {h:+.2f} v {v:+.2f} sd {sd:.4f}')
