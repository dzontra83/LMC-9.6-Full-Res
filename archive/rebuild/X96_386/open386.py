"""Pass acquire.apply's routing result to both CameraManager and its callback.
No new IDs or changes to the lengths of the two code items.
"""
from dex import Dex
import hashlib, struct, zlib
OLD='e4e5b4b5e7f66a749e1e8e23f2c3052c6c5617e6138ae31ec6951321defb7991'

def patch(blob,work):
    assert hashlib.sha256(blob).hexdigest()==OLD
    src=work/'opener385.dex'
    src.write_bytes(blob)
    d=Dex(src)
    b=bytearray(blob)
    string=d.types.index('Ljava/lang/String;')
    def replace(m,start,end,words):
        assert len(words)==end-start
        struct.pack_into('<%dH'%len(words),b,d.code[m]+16+2*start,*words)
    # Handler path. The original nop follows BiFunction.apply. Both reloads
    # of Lpee.a must be superseded, including the pdn expected ID.
    m=26750
    assert d.mname(m).startswith('Lpee;->b(')
    w=d.insns(m)[1]
    assert w[62]==0 and w[65]==0x7a54 and w[69]==0x7c54
    replace(m,62,63,[0x0a0c])
    replace(m,65,67,[0x0a1f,string])
    replace(m,69,71,[0xac07,0])
    # Executor path. Move existing apply before constructing qy so both
    # the constructor and openCamera see routed v12. Drop only a dead
    # iget of c immediately overwritten by f. The original try for the
    # camera manager starts immediately after callback initialization.
    m=33035
    assert d.mname(m).startswith('Lrbh;->z(')
    w=d.insns(m)[1]
    assert w[251]==0 and w[191]==w[193]==0xd054
    assert d.fname(w[192]).startswith('Lrbh;->c:')
    replace(m,189,252,w[234:251]+(0x0c0c,0x0c1f,string)+w[189:191]+w[193:234])
    pos=d.code[m]+16+4*((len(w)+1)//2)+2*8
    assert struct.unpack_from('<IH',b,pos)==(218,47)
    struct.pack_into('<IH',b,pos,236,29)
    b[12:32]=hashlib.sha1(b[32:]).digest()
    struct.pack_into('<I',b,8,zlib.adler32(b[12:]))
    dst=work/'classes2.dex'
    dst.write_bytes(b)
    new=Dex(dst)
    changed={i for i in d.code if d.insns(i)!=new.insns(i)}
    assert d.code==new.code and changed=={26750,33035}
    print('Checked classes2, changed two of',len(d.code),'method bodies. SHA-256',hashlib.sha256(b).hexdigest())
    return bytes(b),'\n'.join(new.dis(i) for i in sorted(changed))
