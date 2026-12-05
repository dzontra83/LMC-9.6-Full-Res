from glh import *
import sys
W,H=256,256
def hdr(quad): return "#version 320 es\n"+blk('kExtensionTextureGather')+blk('kDefAndroid')+(blk('kDefQuadBayer') if quad else '')+blk('kDefBayerRggb')+blk('kDefCopy16BitExtractedBayerTex')+blk('kTypePrecision')+blk('kUniformTexSize')
def msrc(quad): return hdr(quad)+blk('kMergeUniforms')+blk('kMergeDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputMergeWeightGb')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kMergeFunctions')+blk('kMergeEntryPoint')
def withmerge(src,merge,defs=''):
    src=src.replace('void SampleNeighborhoodRBF(','void X96NatSampleNeighborhoodRBF(',1)
    i=src.index('void main()'); return src[:i]+defs+open(merge).read()+'\n'+src[i:]
extq=program(hdr(1)+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
extb=program(hdr(0)+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
progs={'bayer-ref':(program(msrc(0)),0),'quad-native':(program(msrc(1)),1),'x217':(program(withmerge(msrc(1),'x217_merge_217.glsl')),1)}
for name,defs in [('x218',''),('x218 R1',"#define X96_R 1\n"),('x218 iso',"#define X96_ALONG 1.0\n#define X96_ACROSS 1.0\n"),('x218 a.2',"#define X96_ALONG 0.2\n"),('x218 a.2 x.7',"#define X96_ALONG 0.2\n#define X96_ACROSS 0.7\n"),('x218 a.5 x1',"#define X96_ALONG 0.5\n#define X96_ACROSS 1.0\n")]+[(n,d) for n,d in [(a,b) for a,b in []]]:
    progs[name]=(program(withmerge(msrc(1),'x218_merge.glsl',defs)),1)
ys,xs=np.mgrid[0:H,0:W].astype(np.float64)
SL=0.37
def scene(kind,dx,dy):
    x=xs+0.5+dx; y=ys+0.5+dy
    if kind=='edge': g=np.clip((x+SL*y-128)/0.6+0.5,0,1)*0.6+0.2
    elif kind=='wire': d=np.abs((x+SL*y-128)/np.hypot(1,SL)); g=0.75-0.55*np.clip(1.6-d,0,1)
    elif kind=='lines': g=0.5+0.4*np.sin(2*np.pi*(x*0.9+y*0.35)/6.0)
    elif kind=='zone': g=0.5+0.4*np.cos(((x-W/2)**2+(y-H/2)**2)/180.0)
    return np.stack([g*0.9,g,g*0.8],-1)
def mosaic(rgb,quad):
    s=1 if quad else 0
    qc=((ys.astype(int)>>s)&1)*2+((xs.astype(int)>>s)&1)
    return np.round(np.choose(qc,[rgb[...,0],rgb[...,1],rgb[...,1],rgb[...,2]])*4000).astype(np.uint16)
n=np.array([1,SL])/np.hypot(1,SL); tt=np.array([-n[1],n[0]])
def precision(kind):
    if kind=='iso': return np.array([2.0,2.0,0.0])
    a,b=6.0,0.6; C=a*np.outer(n,n)+b*np.outer(tt,tt); return np.array([C[0,0],C[1,1],C[0,1]])
rej=tex_f32(np.ones((H//2,W//2),np.float32))
U_={'tex_size':(W//2,H//2,2/W,2/H),'frame_info':(0,0,1,0),'flow_scale_offset':(1,1,0,0),'black_levels_times_gains':(0,0,0,0),'gains':(1,1,1,1),'frame_border_padded':(0,0,1,1),'cov_range_rg':(0,1,0,1),'cov_range_b':(0,1)}
rng=np.random.default_rng(3)
def run(kind,cov,nf):
    shifts=[(0.0,0.0)]+[tuple(rng.uniform(-0.6,0.6,2)) for _ in range(nf-1)]
    ct=tex_f32(np.tile(np.append(precision(cov),0).astype(np.float32),(H//2,W//2,1)))
    out={}
    for name,(p,quad) in progs.items():
        acc=np.zeros((H,W,3)); wac=np.zeros((H,W,3))
        for dx,dy in shifts:
            raw=mosaic(scene(kind,dx,dy),quad)
            e,=render(extq if quad else extb,W//2,H//2,{'bayer_texture':tex_u16(raw)},{'tex_size':(W,H,1/W,1/H),'crop_offset':(0,0)})
            fl=tex_f32(np.tile(np.array([-dx/W,-dy/H],np.float32),(H//2,W//2,1)))
            c,wgb=render(p,W,H,{'bayer_texture':tex_f32(e),'flow_texture':fl,'kernel_covariance_texture':ct,'rejection_texture':rej},U_,nout=2)
            acc+=c[...,:3]; wac+=np.stack([c[...,3],wgb[...,0],wgb[...,1]],-1)
        out[name]=acc/np.maximum(wac,1e-9)/4000.0
    return out
def jag(o,kind):
    G=o[...,1]; xsub=[]
    lvl=0.5 if kind=='edge' else None
    for r in range(40,H-40):
        row=G[r]
        if kind=='edge':
            i=np.where((row[:-1]<lvl)&(row[1:]>=lvl))[0]; i=i[(i>60)&(i<200)]
            if len(i)!=1: xsub.append(np.nan); continue
            i=i[0]; xsub.append(i+(lvl-row[i])/(row[i+1]-row[i]))
        else:
            x0=int(round(128-SL*(r+0.5)))-6; seg=row[x0:x0+12]; i=np.argmin(seg)
            if 0<i<len(seg)-1:
                a,b,c=seg[i-1],seg[i],seg[i+1]; xsub.append(x0+i+0.5*(a-c)/(a-2*b+c+1e-12))
            else: xsub.append(np.nan)
    xsub=np.array(xsub); r=np.arange(40,H-40); m=~np.isnan(xsub)
    fit=np.polyfit(r[m],xsub[m],1); res=xsub[m]-np.polyval(fit,r[m])
    return np.sqrt(np.mean(res**2)), m.mean()
def width(o):
    G=o[...,1]; ws=[]
    for r in range(60,H-60,7):
        row=G[r,40:220]; lo,hi=0.2+0.06,0.8-0.06
        try: ws.append(np.argmax(row>hi)-np.argmax(row>lo))
        except: pass
    return np.mean(ws)
def rmse(o,kind):
    best=1
    for sx in np.arange(-1.5,0.51,0.25):
        for sy in np.arange(-1.5,0.51,0.25):
            t=scene(kind,sx,sy)[...,1]; best=min(best,np.sqrt(np.mean((o[16:-16,16:-16,1]-t[16:-16,16:-16])**2)))
    return best
for nf in (1,4):
  for cov in ('aniso','iso'):
    E=run('edge',cov,nf); Wr=run('wire',cov,nf); L=run('lines',cov,nf); Z=run('zone',cov,nf)
    print(f'--- frames={nf} cov={cov}')
    for name in progs:
        je,_=jag(E[name],'edge'); jw,_=jag(Wr[name],'wire')
        print(f'{name:12s} edge-jag {je:.3f}px wire-jag {jw:.3f}px edge10-90 {width(E[name]):.1f}px lines-rmse {rmse(L[name],"lines"):.4f} zone-rmse {rmse(Z[name],"zone"):.4f}')
