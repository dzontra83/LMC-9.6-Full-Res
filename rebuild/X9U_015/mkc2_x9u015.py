#!/usr/bin/env python3
"""X9U_015 classes2.dex = X9U_012's (below) + session type from acquire: right after pmz.d's first
acquire call (pc 31), when GCam's session type v1 is 0 and System.getProperty("acquire") is set (X9U_015 sets "32777"
at camera open for real ids 2-5 unless x9u_ses32777_015_off.txt), v1 = Integer.parseInt(it). Existing ids only:
the property key is the existing string "acquire"; System.getProperty / Integer.parseInt are already referenced.
X9U_012 classes2.dex: one call added to GCam's session creation, Lpmz;->d(Lprr;)V (createCaptureSession with a
SessionConfiguration). Right after GCam's own optional setSessionParameters (pc 77, also the target of 'no session
parameters' at pc 66), before setInputConfiguration / createCaptureSession:

    ((BiFunction) Class.forName("acquire").newInstance()).apply(sessionConfiguration v0, this.a /* CameraDevice */)

The same forName / newInstance / apply pattern (and the same method, field, type and string ids) that pmz.d already
uses twice at pc 16-28 and 33-45, so no new ids. The result is ignored. acquire.apply (classes5, temp_x9u012.py) adds
the OPPO session parameters there; everything it does runs inside its own catch-all.

Usage: python3 mkc2_x9u012.py <X96_451 classes2.dex> <out classes2.dex>
"""
import hashlib, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'dex'))
from dex import Dex                   # noqa: E402
import dexpatch                       # noqa: E402

PARENT_C2 = 'b1959486838612f7ecd292d312e4cdfc2d4ef8b37fde706dc3489206a002ae77'   # X96_451 classes2 (= X9U_007-011)

src, out = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
assert hashlib.sha256(raw).hexdigest() == PARENT_C2, 'not X96_451 classes2'
d = Dex(src)
(mi,) = [i for i in d.code if d.mname(i) == 'Lpmz;->d(Lprr;)V']
c = dexpatch.Code(d.b, d.code[mi])
w = c.w
# the existing pattern: 16 const-string v3 'acquire'; 18 forName; 21 move-result-object v3; 22 newInstance;
# 25 move-result-object v3; 26 check-cast v3 BiFunction; 28 invoke-interface {v7, v2} apply  (result unused)
# 31 iget-object v4, v6, pmz.a (CameraDevice); 45 invoke-interface {v3, v4, v2} apply
assert d.strings[w[17]] == 'acquire' and w[16] == 0x031a
assert d.mname(w[19]) == 'Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;' and w[21] == 0x030c
assert d.mname(w[23]) == 'Ljava/lang/Class;->newInstance()Ljava/lang/Object;' and w[25] == 0x030c
assert w[26] == 0x031f and d.types[w[27]] == 'Ljava/util/function/BiFunction;'
assert w[31] == 0x6454 and d.fname(w[32]) == 'Lpmz;->a:Landroid/hardware/camera2/CameraDevice;'
assert w[45] == 0x3072 and d.mname(w[46]).startswith('Ljava/util/function/BiFunction;->apply') and w[47] == 0x243
assert w[61] & 255 == 0x70 and d.mname(w[62]).startswith('Landroid/hardware/camera2/params/SessionConfiguration;-><init>')
assert w[61] >> 12 == 5 and w[63] & 15 == 0                    # v0 = the SessionConfiguration
assert d.mname(w[75]).endswith('setSessionParameters(Landroid/hardware/camera2/CaptureRequest;)V')
assert w[66] & 255 == 0x38 and w[67] == 77 - 66                 # if-eqz v1 -> 77 (no GCam session parameters)
assert w[77] & 255 == 0x54 and d.mname(w[99]).endswith('createCaptureSession(Landroid/hardware/camera2/params/SessionConfiguration;)V')
assert c.regs == 8 and c.ins == 2 and c.outs >= 3


def block(base, na):
    return w[16:28] + w[31:33] + [0x3072, w[46], 0x403]           # apply {v3, v0, v4}


L = dexpatch.insert(c, 77, block)
# X9U_015: session type override at pc 31 (after the first acquire call; v1 = prr.a read at pc 2, used at pc 61)
assert w[2] == 0x7152 and d.fname(w[3]) == 'Lprr;->a:I'
GP = [i for i in d.find('Ljava/lang/System;', 'getProperty') if d.mname(i).endswith('(Ljava/lang/String;)Ljava/lang/String;')][0]
PI = [i for i in d.find('Ljava/lang/Integer;', 'parseInt') if d.mname(i).endswith('(Ljava/lang/String;)I')][0]
assert w[31] == 0x6454 and w[33] == 0x031a                    # v3 / v4 are rewritten at 31 / 33: free here; v5 at 56


def block31(base, na):
    return [0x0139, 14,                    # if-nez v1, +14 (GCam asked for a special session type: keep it)
            0x031a, w[17],                 # const-string v3, 'acquire'
            0x1071, GP, 0x0003,            # invoke-static {v3}, System.getProperty
            0x030c,                        # move-result-object v3
            0x0338, 6,                     # if-eqz v3, +6
            0x1071, PI, 0x0003,            # invoke-static {v3}, Integer.parseInt
            0x010a]                        # move-result v1


L31 = dexpatch.insert(c, 31, block31)
dexpatch.check(c)
new = dexpatch.relocate(raw, {mi: c.build()})
open(out, 'wb').write(new)
e = Dex(out)
print('\n'.join(e.dis(mi).split('\n')[1:60]))
print('classes2 Lpmz;->d: %d words at pc 77, %d at pc 31' % (L, L31))
