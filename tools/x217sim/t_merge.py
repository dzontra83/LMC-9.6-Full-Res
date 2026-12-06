from hx import *
msrc=hdr+blk('kMergeUniforms')+blk('kMergeDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputMergeWeightGb')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kMergeFunctions')+blk('kMergeEntryPoint')
nat=program(msrc); s,w=crw(msrc,0); assert w==1,w; ours=program(s)
W=H=256; rng=np.random.default_rng(0)
def stats(o,b=12):
    o=o[b:-b,b:-b]; r=o-o.mean(); v=r.var()
    return (r[:,1:]*r[:,:-1]).mean()/v, (r[1:]*r[:-1]).mean()/v, np.sqrt(v)
rej=tex_f32(np.ones((H//2,W//2),np.float32))
for prec in (0.5,1.0,2.0,4.0):
    cov=tex_f32(np.tile(np.array([prec,prec,0.0,0.0],np.float32),(H//2,W//2,1)))
    U_={'tex_size':(W//2,H//2,2/W,2/H),'frame_info':(0,0,1,0),'flow_scale_offset':(1,1,0,0),'black_levels_times_gains':(0,0,0,0),'gains':(1,1,1,1),
        'frame_border_padded':(0,0,1,1),'cov_range_rg':(0,1,0,1),'cov_range_b':(0,1)}
    for nframes in (1,8):
        acc={k:np.zeros((H,W,3)) for k in ('native','ours')}; wac={k:np.zeros((H,W,3)) for k in acc}
        for f in range(nframes):
            raw=np.round(1000+rng.normal(0,20,(H,W))).astype(np.uint16)
            dx,dy=(0,0) if f==0 else tuple(rng.uniform(-1.5,1.5,2))
            et=tex_f32(extract(raw)); flw=tex_f32(np.tile(np.array([dx/W,dy/H],np.float32),(H//2,W//2,1)))
            for nm,p in (('native',nat),('ours',ours)):
                c,wgb=render(p,W,H,{'bayer_texture':et,'flow_texture':flw,'kernel_covariance_texture':cov,'rejection_texture':rej},U_,nout=2)
                acc[nm]+=c[...,:3]; wac[nm]+=np.stack([c[...,3],wgb[...,0],wgb[...,1]],-1)
        for nm in acc:
            o=acc[nm]/wac[nm]; h,v,sd=stats(o[...,1]); hr,vr,_=stats(o[...,0])
            print(f'prec {prec} frames {nframes} {nm:6s}: G corr h {h:+.2f} v {v:+.2f} sd {sd:5.2f} | R corr h {hr:+.2f} v {vr:+.2f}')
