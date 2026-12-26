"""Colours of the live viewfinder against the saved photo: the shader of X96Lut492 and the one LMC uses for the photo (GPUImage lookup, taken out of the APK's smali at run time) on the same table, on Mesa.
python3 -I colour492.py SMALI_OF_CLASSES4        (needs gcc, EGL + GLES headers, numpy). Table = LMC's r2.a, written after its code: node = value x (size - 2), so white is read one node too low."""
import os, re, subprocess, sys, tempfile, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; S4 = Path(sys.argv[1]).resolve(); os.chdir(tempfile.mkdtemp()); subprocess.run(['gcc', '-O2', '-w', str(HERE / 'colour492.c'), '-o', 't', '-lEGL', '-lGLESv2'], check=True)
src=(HERE.parent/'src/X96Lut492.java').read_text()
vs=re.search(r'VS = "(.*?)";\n',src).group(1).replace('\\n','\n')
f=re.search(r'FS = "(.*?)"\n\s*\+ "(.*?)";\n',src,re.S); fs=(f.group(1)+f.group(2)).replace('\\n','\n')
Path('vs.txt').write_text(vs); Path('fs_orig.txt').write_text(fs)
Path('fs_2d.txt').write_text(fs.replace('#extension GL_OES_EGL_image_external_essl3 : require\n','').replace('samplerExternalOES','sampler2D'))
g=[l for l in (S4/'jp/co/cyberagent/android/gpuimage/filter/GPUImageLookupFilter.smali').read_text().split('\n') if 'inputImageTexture2;' in l and 'const-string' in l][0]
Path('gpuimage.txt').write_text(re.search(r'const-string v0, "(.*)"',g).group(1).replace('\\n','\n'))
def cube(N,kind,rng):
    a=np.linspace(0,1,N); b,g,r=np.meshgrid(a,a,a,indexing='ij'); x=np.stack([r,g,b],-1)
    if kind=='same': y=x
    else:
        y=x**np.array([.85,1.0,1.15]); s=np.array([[1.15,-.1,-.05],[-.05,1.1,-.05],[-.08,-.12,1.2]]); y=np.clip(y@s.T,0,1); y=.5-np.sin(np.arcsin(1-2*y)/3)*(1)+0; y=np.clip(y+rng.uniform(-.004,.004,y.shape),0,1)
    return y.reshape(-1,3)                      # .cube order: red fastest
def r2a(L,N):                                   # r2.a.c / g: node = value * (N - 2)
    k=np.arange(64)/63.; s=np.float32(k)*(N-2); i=np.floor(s).astype(int); t=s-i; L=L.reshape(N,N,N,3).astype(np.float32); o=np.zeros((64,64,64,3))
    B,G,R=np.meshgrid(range(64),range(64),range(64),indexing='ij')
    for db in (0,1):
        for dg in (0,1):
            for dr in (0,1):
                w=(t[B] if db else 1-t[B])*(t[G] if dg else 1-t[G])*(t[R] if dr else 1-t[R]); o+=w[...,None]*L[i[B]+db,i[G]+dg,i[R]+dr]
    return np.floor(o*255+.5).astype(np.uint8)   # [b][g][r]
rng=np.random.default_rng(5); W,H=512,512; img=np.concatenate([rng.integers(0,256,(W*H,3),dtype=np.uint8),np.full((W*H,1),255,np.uint8)],1); img[:256,:3]=np.arange(256)[:,None]; img.tofile('img')
def unfold(px):                                  # = X96Lut492.unfold
    o=np.zeros((64,64,64,4),np.uint8)
    for b in range(64):
        for g_ in range(64): q=((b>>3)*64+g_); o[b,g_]=px[q,(b&7)*64:(b&7)*64+64]
    return o
bad=0
for N,kind,am in ((33,'film',.9),(32,'film',1),(64,'film',.9),(17,'film',.5),(33,'same',1),(65,'same',1)):
    t=r2a(cube(N,kind,rng),N); px=np.zeros((512,512,4),np.uint8); px[...,3]=255
    for b in range(64): px[(b//8)*64:(b//8)*64+64,(b%8)*64:(b%8)*64+64,:3]=t[b]
    px.tofile('l2'); u=unfold(px); assert (u[...,:3]==t).all(); u.tofile('l3')
    out=subprocess.run(['./t',str(W),str(H),'img','l2','l3',str(am),'o'],capture_output=True,text=True); 
    if (N,kind)==(33,'film'): print(out.stdout,out.stderr)
    A,B=(np.fromfile('o'+c,np.uint8).reshape(-1,4)[:,:3].astype(int) for c in 'AB'); d=abs(A-B); print(N,kind,am,'viewfinder against saved photo: largest difference',d.max(),'of 255, mean %.3f'%d.mean(),'| changed by the LUT (mean) %.1f'%abs(B-img[:,:3].astype(int)).mean(),'| white ->',B[255],'black ->',B[0]); bad|=d.max()>2
# turned by the camera's matrix: portrait out of a lying sensor picture
im2=np.zeros((H,W,4),np.uint8); im2[...,3]=255; im2[:H//2,:W//2,0]=255; im2[:H//2,W//2:,1]=255; im2[H//2:,:W//2,2]=255; im2[H//2:,W//2:,:3]=255; im2.tofile('img2'); subprocess.run(['./t',str(W),str(H),'img2','l2','l3','0','p','1']); r=np.fromfile('pA',np.uint8).reshape(H,W,4); print('corners after the matrix (0,0),(1,0),(0,1),(1,1):',[tuple(r[y,x,:3]) for y,x in ((5,5),(5,-5),(-5,5),(-5,-5))])
print('ALL OK' if not bad else 'WRONG')
