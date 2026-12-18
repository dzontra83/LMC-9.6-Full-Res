#!/usr/bin/env python3
"""X96_251 helper part: the automatic (no-marker) local white balance of X96_250 decides on the scene light instead of
the viewfinder ISO alone. 250 used viewfinder ISO >= 3200, but the tele reaches ISO 3200-5100 in an ordinary lit room
(owner 06:42: bathroom with the light on treated as dark, image cold / grey). Now: viewfinder exposure time x ISO at the
shutter >= 400 ISO*s (owner's dark scenes: 80 ms x 12800 = 1024; lit bathroom 95-205; lamp / lit wall 9-14).
freeze212() also freezes X96VET -> X96SVET251 next to X96SVISO212 (crg212 runs when the shot is processed). Markers
unchanged (off / strong / on). NIGHT_RGB log gets ' vfETxISO=' (ISO*s, -1 = not measured / a marker decided).
RAW_DUMP meta prints X96SVET251 too."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_251' in src: sys.exit('already patched for 251')
assert hashlib.sha256(src.encode()).hexdigest().startswith('64a8725d7a1c'), 'expected the exact X96_250 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
# freeze212: also the viewfinder exposure time
rep("""    a.cs(1,S('X96SVISO212')); a.inv(0x72,mput,[0,1,2]); a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_freeze212=(3,0,3,w,""",
"""    a.cs(1,S('X96SVISO212')); a.inv(0x72,mput,[0,1,2]); a.L('r')
    a.cs(1,S('X96VET')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'r2'); a.cs(1,S('X96SVET251')); a.inv(0x72,mput,[0,1,2])   # X96_251
    a.L('r2'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_freeze212=(3,0,3,w,""")
# crg212: v11 = ET x ISO (ISO*s) for the log, -1 until measured
rep("""    a.cs(9,S('x96_wb247_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'wb2247')""",
"""    # X96_251: the automatic case needs viewfinder ET x ISO >= 400 ISO*s (frozen at the shutter), not ISO >= 3200
    a.raw(0x12|11<<8|0xf<<12)                                                                  # v11 = -1 (log; kept in X96VEXP251, v11 is reused)
    a.cs(9,S('x96_wb247_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'wb2247')""")
rep("""    a.L('wb3250'); a.c16(9,3200); a.b22(0x34,12,9,'wb2247'); a.raw(0x15|9<<8,100); a.raw(0xb6|8<<8|9<<12); a.raw(0xd6|8<<8|8<<12,128)""",
"""    a.L('wb3250'); a.cs(1,S('X96SVET251')); a.inv(0x72,mget,[10,1]); a.mro(2); a.iof(3,2,tLNG); a.b21(0x39,3,'et251')
    a.cs(1,S('X96VET')); a.inv(0x72,mget,[10,1]); a.mro(2); a.iof(3,2,tLNG); a.b21(0x38,3,'wb2247')
    a.L('et251'); a.t21(0x1f,2,tLNG); a.inv(0x6e,llv,[2]); a.mrw(4)                        # v4:v5 = ET ns
    a.raw(0x81|6<<8|12<<12); a.raw(0xbd|4<<8|6<<12)                                           # v4:v5 = ET ns x ISO (v12)
    a.raw(0x04|0<<8|4<<12); a.raw(0x17|2<<8,1000000000&0xffff,1000000000>>16); a.raw(0xbe|0<<8|2<<12); a.raw(0x84|11<<8|0<<12)   # v11 = ISO*s
    a.raw(0x18|6<<8,400000000000&0xffff,(400000000000>>16)&0xffff,(400000000000>>32)&0xffff,0)   # 400 ISO*s in ns
    a.raw(0x31|3<<8,4|6<<8); a.b21(0x3a,3,'wb2247')                                           # ET x ISO < 400: no shift
    a.raw(0x15|9<<8,100); a.raw(0xb6|8<<8|9<<12); a.raw(0xd6|8<<8|8<<12,128)""")
rep("""    a.L('wb2247')
    a.cs(9,S('x96_neutral244_strong.txt'));""", """    a.L('wb2247'); a.inv(0x71,g.M(INT,'valueOf','(I)'+INT),[11]); a.mro(1); a.cs(2,S('X96VEXP251')); a.inv(0x72,mput,[10,2,1])   # X96_251 log
    a.cs(9,S('x96_neutral244_strong.txt'));""")
rep("""    app(a,0,1,' viewfinderISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,1,' changed=');""",
"""    app(a,0,1,' viewfinderISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,1,' vfETxISO='); a.inv(0x71,getp,[]); a.mro(3); a.cs(1,S('X96VEXP251')); a.inv(0x72,mget,[3,1]); a.mro(1); a.inv(0x6e,sbo,[0,1]); app(a,0,1,' changed=');""")
rep("""    for key in ('X96ZET','X96ZISO','X96VET','X96VISO','X96SVISO212'):""", """    for key in ('X96ZET','X96ZISO','X96VET','X96VISO','X96SVISO212','X96SVET251'):""")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
