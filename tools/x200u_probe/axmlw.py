import struct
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

