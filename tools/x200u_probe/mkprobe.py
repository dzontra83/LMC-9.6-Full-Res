import sys, struct, zipfile
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../dex'))
from xasm import DexGen, A

P='Lx/P;'; ACT='Landroid/app/Activity;'; SB='Ljava/lang/StringBuilder;'; STR='Ljava/lang/String;'; OBJ='Ljava/lang/Object;'
CM='Landroid/hardware/camera2/CameraManager;'; CC='Landroid/hardware/camera2/CameraCharacteristics;'
KEY='Landroid/hardware/camera2/CameraCharacteristics$Key;'; TV='Landroid/widget/TextView;'; SV='Landroid/widget/ScrollView;'
VIEW='Landroid/view/View;'; CTX='Landroid/content/Context;'
g=DexGen()
M=g.M; S=g.S; T=g.T; F=g.Fd
fTV=F(P,'tv',TV)
def app(a, sbr, sr):  # sb.append(String)
    a.inv(0x6e, M(SB,'append','('+STR+')'+SB), [sbr, sr])
def appc(a, sbr, s, tmp):
    a.cs(tmp, S(s)); app(a, sbr, tmp)

# <init>
a=A(); a.inv(0x70, M(ACT,'<init>','()V'), [0]); a.raw(0x0e); c_init=(1,1,1,a.done())

# onCreate: v4 this, v5 bundle
a=A()
a.inv(0x6f, M(ACT,'onCreate','(Landroid/os/Bundle;)V'), [4,5])
a.t21(0x22,0,T(TV)); a.inv(0x70, M(TV,'<init>','('+CTX+')V'), [0,4])
a.c4(1,1); a.inv(0x6e, M(TV,'setTextIsSelectable','(Z)V'), [0,1])
a.raw(0x5b | 0<<8 | 4<<12, fTV)
a.t21(0x22,1,T(SV)); a.inv(0x70, M(SV,'<init>','('+CTX+')V'), [1,4])
a.inv(0x6e, M(SV,'addView','('+VIEW+')V'), [1,0])
a.inv(0x6e, M(ACT,'setContentView','('+VIEW+')V'), [4,1])
a.cs(0, S('android.permission.CAMERA'))
a.inv(0x6e, M(ACT,'checkSelfPermission','('+STR+')I'), [4,0]); a.mr(1)
a.b21(0x38,1,'go')
a.c4(1,1); a.raw(0x23 | 2<<8 | 1<<12, T('['+STR)); a.c4(3,0); a.raw(0x4d | 0<<8, 2 | 3<<8)
a.inv(0x6e, M(ACT,'requestPermissions','(['+STR+'I)V'), [4,2,1]); a.raw(0x0e)
a.L('go'); a.inv(0x6e, M(P,'go','()V'), [4]); a.raw(0x0e)
c_create=(6,2,3,a.done())

# onRequestPermissionsResult(I,[String,[I)
a=A(); a.inv(0x6e, M(P,'go','()V'), [0]); a.raw(0x0e); c_perm=(4,4,1,a.done())

# go(): this v11
a=A()
a.L('t0')
a.t21(0x22,0,T(SB)); a.inv(0x70, M(SB,'<init>','()V'), [0])
appc(a,0,'Xenius camera probe v1\npkg=',2)
a.inv(0x6e, M(ACT,'getPackageName','()'+STR), [11]); a.mro(2); app(a,0,2)
appc(a,0,'\nmodel=',2); a.raw(0x62 | 2<<8, F('Landroid/os/Build;','MODEL',STR)); app(a,0,2)
appc(a,0,'\nbuild=',2); a.raw(0x62 | 2<<8, F('Landroid/os/Build;','DISPLAY',STR)); app(a,0,2)
appc(a,0,'\nsdk=',2); a.raw(0x60 | 2<<8, F('Landroid/os/Build$VERSION;','SDK_INT','I'))
a.inv(0x6e, M(SB,'append','(I)'+SB), [0,2])
a.cs(1, S('camera')); a.inv(0x6e, M(ACT,'getSystemService','('+STR+')'+OBJ), [11,1]); a.mro(1); a.t21(0x1f,1,T(CM))
a.inv(0x6e, M(CM,'getCameraIdList','()['+STR), [1]); a.mro(2)
a.inv(0x71, M('Ljava/util/Arrays;','toString','(['+OBJ+')'+STR), [2]); a.mro(2)
appc(a,0,'\ncameraIdList=',3); app(a,0,2); appc(a,0,'\n',3)
a.c4(3,0); a.c16(4,40)
a.L('lp'); a.b22(0x35,3,4,'end')
a.inv(0x71, M(STR,'valueOf','(I)'+STR), [3]); a.mro(5)
a.inv(0x70, M(P,'dump','('+SB+CM+STR+')V'), [11,0,1,5])
a.raw(0xd8 | 3<<8, 3 | 1<<8); a.go('lp')
a.L('end')
a.inv(0x70, M(P,'save','('+SB+')'+STR), [11,0]); a.mro(5)
a.inv(0x6e, M(SB,'toString','()'+STR), [0]); a.mro(7)
a.inv(0x6e, M(STR,'length','()I'), [7]); a.mr(8); a.c32(9,60000)
a.b22(0x37,8,9,'short'); a.c4(8,0); a.inv(0x6e, M(STR,'substring','(II)'+STR), [7,8,9]); a.mro(7)
a.L('short')
a.t21(0x22,6,T(SB)); a.inv(0x70, M(SB,'<init>','()V'), [6]); app(a,6,5); appc(a,6,'\n\n',8); app(a,6,7)
a.inv(0x6e, M(SB,'toString','()'+STR), [6]); a.mro(6)
a.raw(0x54 | 10<<8 | 11<<12, fTV); a.inv(0x6e, M(TV,'setText','(Ljava/lang/CharSequence;)V'), [10,6])
a.L('t1'); a.raw(0x0e)
a.L('h'); a.raw(0x0d | 1<<8)
a.inv(0x71, M(STR,'valueOf','('+OBJ+')'+STR), [1]); a.mro(1)
a.raw(0x54 | 2<<8 | 11<<12, fTV); a.inv(0x6e, M(TV,'setText','(Ljava/lang/CharSequence;)V'), [2,1]); a.raw(0x0e)
w=a.done(); c_go=(12,1,4,w,[(a.lab['t0'], a.lab['t1']-a.lab['t0'], a.lab['h'])])

# dump(SB, CM, String): this v6, sb v7, cm v8, id v9
a=A()
a.L('a0'); a.inv(0x6e, M(CM,'getCameraCharacteristics','('+STR+')'+CC), [8,9]); a.mro(0); a.L('a1')
appc(a,7,'\n== Camera ',1); app(a,7,9); appc(a,7,'\n',1)
a.inv(0x6e, M(CC,'getKeys','()Ljava/util/List;'), [0]); a.mro(1)
a.inv(0x72, M('Ljava/util/List;','iterator','()Ljava/util/Iterator;'), [1]); a.mro(1)
a.L('lp'); a.inv(0x72, M('Ljava/util/Iterator;','hasNext','()Z'), [1]); a.mr(2); a.b21(0x38,2,'out')
a.inv(0x72, M('Ljava/util/Iterator;','next','()'+OBJ), [1]); a.mro(2); a.t21(0x1f,2,T(KEY))
a.inv(0x6e, M(KEY,'getName','()'+STR), [2]); a.mro(3); app(a,7,3); appc(a,7,' = ',3)
a.L('b0'); a.inv(0x6e, M(CC,'get','('+KEY+')'+OBJ), [0,2]); a.mro(3)
a.inv(0x71, M(P,'str','('+OBJ+')'+STR), [3]); a.mro(3); a.L('b1')
app(a,7,3); appc(a,7,'\n',3); a.go('lp')
a.L('out'); a.raw(0x0e)
a.L('hb'); appc(a,7,'<error>\n',3); a.go('lp')
a.L('ha'); a.raw(0x0d | 0<<8)
appc(a,7,'\n== Camera ',1); app(a,7,9); appc(a,7,': not accessible: ',1)
a.inv(0x71, M(STR,'valueOf','('+OBJ+')'+STR), [0]); a.mro(0); app(a,7,0); appc(a,7,'\n',1); a.raw(0x0e)
w=a.done()
c_dump=(10,4,2,w,[(a.lab['a0'],a.lab['a1']-a.lab['a0'],a.lab['ha']),(a.lab['b0'],a.lab['b1']-a.lab['b0'],a.lab['hb'])])

# str(Object) static: v5
a=A()
a.b21(0x39,5,'nn'); a.cs(0,S('null')); a.raw(0x11)
a.L('nn'); a.iof(0,5,T('['+OBJ)); a.b21(0x38,0,'prim')
a.t21(0x1f,5,T('['+OBJ)); a.inv(0x71, M('Ljava/util/Arrays;','deepToString','(['+OBJ+')'+STR), [5]); a.mro(0); a.raw(0x11)
a.L('prim'); a.inv(0x6e, M(OBJ,'getClass','()Ljava/lang/Class;'), [5]); a.mro(0)
a.inv(0x6e, M('Ljava/lang/Class;','isArray','()Z'), [0]); a.mr(0); a.b21(0x39,0,'arr')
a.inv(0x71, M(STR,'valueOf','('+OBJ+')'+STR), [5]); a.mro(0); a.raw(0x11)
a.L('arr'); a.inv(0x71, M('Ljava/lang/reflect/Array;','getLength','('+OBJ+')I'), [5]); a.mr(1)
a.t21(0x22,2,T(SB)); a.inv(0x70, M(SB,'<init>','()V'), [2]); appc(a,2,'[',3); a.c4(0,0)
a.L('al'); a.b22(0x35,0,1,'ae'); a.b21(0x38,0,'nosep'); appc(a,2,', ',3)
a.L('nosep'); a.inv(0x71, M('Ljava/lang/reflect/Array;','get','('+OBJ+'I)'+OBJ), [5,0]); a.mro(3)
a.inv(0x6e, M(SB,'append','('+OBJ+')'+SB), [2,3]); a.raw(0xd8 | 0<<8, 0 | 1<<8); a.go('al')
a.L('ae'); appc(a,2,']',3); a.inv(0x6e, M(SB,'toString','()'+STR), [2]); a.mro(0); a.raw(0x11)
c_str=(6,1,2,a.done())

# save(SB) -> String: this v8, sb v9
CV='Landroid/content/ContentValues;'; CR='Landroid/content/ContentResolver;'; URI='Landroid/net/Uri;'
a=A()
a.L('t0')
a.t21(0x22,0,T(CV)); a.inv(0x70, M(CV,'<init>','()V'), [0])
a.t21(0x22,3,T(SB)); a.inv(0x70, M(SB,'<init>','()V'), [3]); appc(a,3,'x200probe_',1)
a.inv(0x6e, M(ACT,'getPackageName','()'+STR), [8]); a.mro(1); app(a,3,1); appc(a,3,'.txt',1)
a.inv(0x6e, M(SB,'toString','()'+STR), [3]); a.mro(2)
PUT=M(CV,'put','('+STR+STR+')V')
a.cs(1,S('_display_name')); a.inv(0x6e,PUT,[0,1,2])
a.cs(1,S('mime_type')); a.cs(3,S('text/plain')); a.inv(0x6e,PUT,[0,1,3])
a.cs(1,S('relative_path')); a.cs(3,S('Download/')); a.inv(0x6e,PUT,[0,1,3])
a.inv(0x6e, M(ACT,'getContentResolver','()'+CR), [8]); a.mro(4)
a.raw(0x62 | 5<<8, F('Landroid/provider/MediaStore$Downloads;','EXTERNAL_CONTENT_URI',URI))
a.inv(0x6e, M(CR,'insert','('+URI+CV+')'+URI), [4,5,0]); a.mro(5)
a.inv(0x6e, M(CR,'openOutputStream','('+URI+')Ljava/io/OutputStream;'), [4,5]); a.mro(6)
a.inv(0x6e, M(SB,'toString','()'+STR), [9]); a.mro(7)
a.inv(0x6e, M(STR,'getBytes','()[B'), [7]); a.mro(7)
a.inv(0x6e, M('Ljava/io/OutputStream;','write','([B)V'), [6,7])
a.inv(0x6e, M('Ljava/io/OutputStream;','close','()V'), [6])
a.t21(0x22,3,T(SB)); a.inv(0x70, M(SB,'<init>','()V'), [3]); appc(a,3,'Saved to Download/',1); app(a,3,2)
a.inv(0x6e, M(SB,'toString','()'+STR), [3]); a.mro(3); a.L('t1'); a.raw(0x11 | 3<<8)
a.L('h'); a.raw(0x0d | 0<<8)
a.inv(0x71, M(STR,'valueOf','('+OBJ+')'+STR), [0]); a.mro(0)
a.t21(0x22,3,T(SB)); a.inv(0x70, M(SB,'<init>','()V'), [3]); appc(a,3,'Save failed: ',1); app(a,3,0)
a.inv(0x6e, M(SB,'toString','()'+STR), [3]); a.mro(3); a.raw(0x11 | 3<<8)
w=a.done(); c_save=(10,2,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

g.cls(P, ACT, 0x1,
      [('<init>','()V',0x10001,c_init), ('dump','('+SB+CM+STR+')V',0x2,c_dump), ('save','('+SB+')'+STR,0x2,c_save),
       ('str','('+OBJ+')'+STR,0xa,c_str)],
      [('onCreate','(Landroid/os/Bundle;)V',0x4,c_create), ('onRequestPermissionsResult','(I['+STR+'[I)V',0x1,c_perm),
       ('go','()V',0x1,c_go)],
      ifields=[('tv',TV)])
dex=g.build()

# ---------- binary AndroidManifest ----------
ANS='http://schemas.android.com/apk/res/android'
RID={'label':0x01010001,'name':0x01010003,'exported':0x01010010,'minSdkVersion':0x0101020c,
     'versionCode':0x0101021b,'versionName':0x0101021c,'targetSdkVersion':0x01010270}
def axml(pkg, label):
    rnames=sorted(RID, key=lambda k: RID[k])
    strs=list(rnames)
    def si(s):
        if s not in strs: strs.append(s)
        return strs.index(s)
    for s in ['android',ANS]: si(s)
    # elements: (tag, [(name, type, value)])  type: 's' string, 'i' int, 'b' bool
    tree=[('manifest',[('versionCode','i',1),('versionName','s','1.0'),('package','s',pkg)],[
            ('uses-sdk',[('minSdkVersion','i',29),('targetSdkVersion','i',34)],[]),
            ('uses-permission',[('name','s','android.permission.CAMERA')],[]),
            ('application',[('label','s',label)],[
              ('activity',[('name','s','x.P'),('exported','b',True)],[
                ('intent-filter',[],[('action',[('name','s','android.intent.action.MAIN')],[]),
                                      ('category',[('name','s','android.intent.category.LAUNCHER')],[])])])])])]
    def walk(n):
        si(n[0]); [si(x[0]) for x in n[1]]; [si(x[2]) for x in n[1] if x[1]=='s']; [walk(c) for c in n[2]]
    for n in tree: walk(n)
    body=bytearray(); line=[1]
    def chunk(t,hs,payload): return struct.pack('<HHI',t,hs,8+len(payload))+payload
    def node(n):
        tag,attrs,kids=n
        attrs=sorted(attrs, key=lambda x: RID.get(x[0],0x7fffffff))
        ab=b''
        for nm,ty,v in attrs:
            ns=strs.index(ANS) if nm in RID else 0xffffffff
            if ty=='s': raw=si(v); dt=0x03; d=si(v)
            elif ty=='i': raw=0xffffffff; dt=0x10; d=v
            else: raw=0xffffffff; dt=0x12; d=0xffffffff if v else 0
            ab+=struct.pack('<IIIHBBI',ns,si(nm),raw,8,0,dt,d)
        p=struct.pack('<II',line[0],0xffffffff)+struct.pack('<IIHHHHHH',0xffffffff,si(tag),20,20,len(attrs),0,0,0)+ab
        body.extend(chunk(0x102,16,p)); line[0]+=1
        for c in kids: node(c)
        body.extend(chunk(0x103,16,struct.pack('<II',line[0],0xffffffff)+struct.pack('<II',0xffffffff,si(tag)))); line[0]+=1
    nsp=struct.pack('<IIII',1,0xffffffff,strs.index('android'),strs.index(ANS))
    body.extend(chunk(0x100,16,nsp))
    for n in tree: node(n)
    body.extend(chunk(0x101,16,nsp))
    # string pool utf16
    sd=bytearray(); offs=[]
    for s in strs:
        offs.append(len(sd)); e=s.encode('utf-16-le'); sd+=struct.pack('<H',len(s))+e+b'\0\0'
    while len(sd)%4: sd+=b'\0'
    hdr=28; start=hdr+4*len(strs)
    sp=struct.pack('<IIIII',len(strs),0,0,start,0)+b''.join(struct.pack('<I',o) for o in offs)+sd
    pool=struct.pack('<HHI',1,hdr,8+len(sp))+sp
    rm=b''.join(struct.pack('<I',RID[k]) for k in rnames)
    rmap=struct.pack('<HHI',0x180,8,8+len(rm))+rm
    allc=pool+rmap+bytes(body)
    return struct.pack('<HHI',3,8,8+len(allc))+allc

VARIANTS=[('com.xsoftstudio.androtics','Probe FS1'),('com.feisu.cpujkds','Probe FS2'),
          ('com.finalwire.aida64','Probe EXT'),('com.xenius.camprobe','Probe CTRL')]
for pkg,label in VARIANTS:
    out='X200PROBE_%s_UNSIGNED.apk'%pkg.split('.')[-1]
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('AndroidManifest.xml', axml(pkg,label))
        z.writestr('classes.dex', dex)
    print(out)
open('classes.dex','wb').write(dex)
open('AndroidManifest_ctrl.xml','wb').write(axml('com.xenius.camprobe','Probe CTRL'))
