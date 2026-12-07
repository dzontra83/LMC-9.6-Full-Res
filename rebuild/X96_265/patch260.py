#!/usr/bin/env python3
"""X96_260 helper part: no more low-memory kills on quick / big 50 MP bursts (owner 17:29 log z29: Android's exit record
says reason=3 LOW_MEMORY at 17:16 and 17:26; free memory fell from ~4 GB to 1.0-2.0 GB when a shot started while the
previous one was still processing, to 110 MB as the 32-image 50 MP reader filled up, then the kill).
- memv260()I: MemAvailable in MB from /proc/meminfo (-1 if unreadable).
- wait260(): at every 50 MP burst (x145burstready), while free memory < 1500 MB, wait (100 ms steps, at most 3 s) for
  the previous shot to give memory back; logs 'X96_260 MEM wait N ms: avail A -> B MB'.
- cap260(I)I: HDR+e frame count (GCam's max payload frames, decided at the shutter, so GCam and our burst agree) capped
  by free memory: < 2000 MB -> 8, < 3000 MB -> 12, else unchanged ('X96_260 MEM avail=… MB: HDR+e frames 20 -> 12').
  The merge always stays on (owner: fewer frames rather than no merge). ZSL frame counts are not touched (they did not
  run out of memory in z28 / z29).
- Download/x96_memguard260_off.txt turns both off."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_260' in src: sys.exit('already patched for 260')
assert hashlib.sha256(src.encode()).hexdigest().startswith('de01176f05f3'), 'expected the exact X96_259 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("    a.L('x145mfdefault')\n    a.inv(0x71, ivo, [2]); a.mro(14); app(a, 10, 0, ' -> 50 MP HDR+e: ')",
    "    a.L('x145mfdefault')\n    a.inv(0x71, g.M(ME,'cap260','(I)I'), [2]); a.mr(2)   # X96_260: fewer HDR+e frames when memory is low\n"
    "    a.inv(0x71, ivo, [2]); a.mro(14); app(a, 10, 0, ' -> 50 MP HDR+e: ')")
rep("    a.L('x145burstready')\n    a.cs(0, S('shot')); a.inv(0x71, g.M(ME,'mem259','('+STR+')V'), [0])   # X96_259\n",
    "    a.L('x145burstready')\n    a.inv(0x71, g.M(ME,'wait260','()V'), [])   # X96_260\n"
    "    a.cs(0, S('shot')); a.inv(0x71, g.M(ME,'mem259','('+STR+')V'), [0])   # X96_259\n")
CODE = r"""
    # X96_260: memv260()I: MemAvailable MB (-1 unreadable)
    FR6 = 'Ljava/io/FileReader;'; BR6 = 'Ljava/io/BufferedReader;'
    a=A(); a.c4(5,-1); a.L('t0')
    a.t21(0x22,0,g.T(FR6)); a.cs(1,S('/proc/meminfo')); a.inv(0x70,g.M(FR6,'<init>','('+STR+')V'),[0,1])
    a.t21(0x22,2,g.T(BR6)); a.inv(0x70,g.M(BR6,'<init>','(Ljava/io/Reader;)V'),[2,0])
    a.L('lp'); a.inv(0x6e,g.M(BR6,'readLine','()'+STR),[2]); a.mro(3); a.b21(0x38,3,'dn')
    a.cs(4,S('MemAvailable:')); a.inv(0x6e,g.M(STR,'startsWith','('+STR+')Z'),[3,4]); a.mr(4); a.b21(0x38,4,'lp')
    a.cs(4,S('[^0-9]')); a.cs(6,S('')); a.inv(0x6e,g.M(STR,'replaceAll','('+STR+STR+')'+STR),[3,4,6]); a.mro(3)
    a.inv(0x71,g.M(INT,'parseInt','('+STR+')I'),[3]); a.mr(5); a.raw(0xd3|5<<8|5<<12,1024)
    a.L('dn'); a.inv(0x6e,g.M(BR6,'close','()V'),[2])
    a.L('t1'); a.raw(0x0f|5<<8)
    a.L('h'); a.raw(0x0f|5<<8)
    w=a.done(); code_memv260=(8,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    MV = g.M(ME,'memv260','()I')
    # X96_260: wait260(): while avail < 1500 MB, wait 100 ms, at most 3 s
    a=A(); a.L('t0')
    a.cs(0,S('x96_memguard260_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,MV,[]); a.mr(6); a.c16(1,1500); a.b22(0x35,6,1,'r'); a.b21(0x3a,6,'r')            # enough, or unreadable
    a.c4(7,0)
    a.L('lp'); a.c16(1,30); a.b22(0x35,7,1,'dn')
    a.raw(0x16|2<<8,100); a.inv(0x71,sleep,[2,3]); a.raw(0xd8|7<<8,7|1<<8)
    a.inv(0x71,MV,[]); a.mr(8); a.c16(1,1500); a.b22(0x34,8,1,'lp')
    a.L('dn'); a.inv(0x71,MV,[]); a.mr(8)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_260 MEM wait '); a.raw(0xda|1<<8,7|100<<8); a.inv(0x6e,sbI,[0,1])
    app(a,0,1,' ms for the previous shot: avail '); a.inv(0x6e,sbI,[0,6]); app(a,0,1,' -> '); a.inv(0x6e,sbI,[0,8]); app(a,0,1,' MB')
    a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0e)
    w=a.done(); code_wait260=(9,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_260: cap260(I n v8)I: HDR+e frames by free memory
    a=A(); a.raw(0x01|0<<8|8<<12); a.L('t0')
    a.cs(1,S('x96_memguard260_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'r')
    a.inv(0x71,MV,[]); a.mr(2); a.b21(0x3a,2,'r')
    a.c16(3,3000); a.b22(0x35,2,3,'r'); a.c16(4,12); a.c16(3,2000); a.b22(0x35,2,3,'cp'); a.c16(4,8)
    a.L('cp'); a.b22(0x37,8,4,'r'); a.raw(0x01|0<<8|4<<12)
    a.t21(0x22,5,tSB); a.inv(0x70,sbi,[5]); app(a,5,1,'X96_260 MEM avail='); a.inv(0x6e,sbI,[5,2]); app(a,5,1,' MB: HDR+e frames ')
    a.inv(0x6e,sbI,[5,8]); app(a,5,1,' -> '); a.inv(0x6e,sbI,[5,0]); a.inv(0x6e,sbt,[5]); a.mro(5); a.inv(0x71,lg,[5])
    a.L('r'); a.L('t1'); a.raw(0x0f|0<<8)
    a.L('h'); a.raw(0x0f|8<<8)
    w=a.done(); code_cap260=(9,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('exit259','()V',0x9,code_exit259), ",
    "('exit259','()V',0x9,code_exit259), ('memv260','()I',0x9,code_memv260), ('wait260','()V',0x9,code_wait260), ('cap260','(I)I',0x9,code_cap260), ")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
