#!/usr/bin/env python3
"""X96_238 = X96_237 + manual-shutter shots use the ISO of GCam's long (manual) plan frame (helper_gen.py only).
Logs 5c375ed2 / 3244b1ee: GCam's manual-shutter plan can hold a short frame first (e.g. 9.9 ms ISO 171) and then the
125 ms frame (ISO 60); X96_204 took the first plan frame's ISO (X96PISO) for the manual request, so the burst ran
1.3 - 1.7 EV brighter than GCam planned. Now the plan handler also stores X96MISO = ISO of a plan frame with
ET >= 100 ms (the manual frame; X96_144 marks manual above 100 ms), cleared with each new plan; the manual request
uses X96MISO, else X96PISO as before. x96_manualiso238_off.txt: first plan frame's ISO (237 behaviour)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_238' in src: sys.exit('already patched for 238')
assert hashlib.sha256(src.encode()).hexdigest().startswith('e81b6c89'), 'expected the exact X96_237 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a[:80]); src = src.replace(a, b)
rep("a.cs(6, S('X96P2BAD')); a.inv(0x72, mrem, [5, 6])\n    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_147 PLAN_VECTOR frames=')",
    "a.cs(6, S('X96P2BAD')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96MISO')); a.inv(0x72, mrem, [5, 6])   # X96_238\n"
    "    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_147 PLAN_VECTOR frames=')")
rep("    a.L('x147planlog')\n    a.inv(0x71, g.M(ME, 'plan149', '('+OBJ+OBJ+')V'), [2, 13])\n",
    "    a.L('x147planlog')\n"
    "    # X96_238: a plan frame of 100 ms or longer (the manual-shutter frame) -> X96MISO = its ISO\n"
    "    a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(6)\n"
    "    a.raw(0x18 | 8 << 8, 100000000 & 0xffff, (100000000 >> 16) & 0xffff, 0, 0)\n"
    "    a.raw(0x31 | 10 << 8, 6 | 8 << 8); a.b21(0x3a, 10, 'nmiso238')\n"
    "    a.cs(6, S('X96MISO')); a.inv(0x72, mput, [5, 6, 13])\n"
    "    a.L('nmiso238')\n"
    "    a.inv(0x71, g.M(ME, 'plan149', '('+OBJ+OBJ+')V'), [2, 13])\n")
rep("    a.cs(0, S('X96PISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x39, 0, 'mpiso204')   # X96_204: GCam manual ISO\n",
    "    a.cs(0, S('x96_manualiso238_off.txt')); a.inv(0x71, flag154, [0]); a.mr(0); a.b21(0x39, 0, 'pis238')   # X96_238: long plan frame's ISO\n"
    "    a.cs(0, S('X96MISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x39, 0, 'mpiso204')\n"
    "    a.L('pis238')\n"
    "    a.cs(0, S('X96PISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x39, 0, 'mpiso204')   # X96_204: GCam manual ISO\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])
