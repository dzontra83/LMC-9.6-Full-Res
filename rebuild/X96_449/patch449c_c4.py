"""X96_449c classes4 in place: LMC's swipe menus (ModeButton swipe up, OptionsButton swipe down) ignore pinches.
Both onTouch(View, MotionEvent) switch on getActionMasked(): DOWN starts tracking, MOVE triggers the menu after 48 dp,
UP / CANCEL reset, anything else returned without a change. Here 'anything else' (ACTION_POINTER_DOWN = second finger,
POINTER_UP) jumps to the UP / CANCEL reset instead, so a gesture that ever had two fingers can't open a menu.
ModeButton pc 15 goto/16 -> 171 becomes -> 165; OptionsButton pc 15 goto -> 116 becomes -> 110."""
import struct, hashlib, zlib, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dex import Dex

def fixsum(b):
    b[12:32] = hashlib.sha1(bytes(b[32:])).digest(); b[8:12] = struct.pack('<I', zlib.adler32(bytes(b[12:])))

def patch(raw):
    open('/tmp/_c4.dex', 'wb').write(raw); d = Dex('/tmp/_c4.dex'); b = bytearray(raw)
    def ins(name):
        (m,) = [m for m in d.code if d.mname(m).startswith(name)]; return d.code[m] + 16
    U = lambda base, pc: struct.unpack_from('<H', b, base + 2 * pc)[0]
    mb = ins('Lmod/custom/ModeButton;->onTouch(Landroid/view/View;Landroid/view/MotionEvent;)Z')
    assert U(mb, 15) == 0x0029 and U(mb, 16) == 171 - 15, (hex(U(mb, 15)), U(mb, 16))
    assert U(mb, 165) == 0x0512 and U(mb, 171) == 0x0512                       # const/4 v5, 0 at both targets
    struct.pack_into('<H', b, mb + 2 * 16, 165 - 15)
    ob = ins('Lmod/custom/OptionsButton;->onTouch(Landroid/view/View;Landroid/view/MotionEvent;)Z')
    assert U(ob, 15) == ((116 - 15) << 8 | 0x28), hex(U(ob, 15))
    assert U(ob, 110) == 0x0812 and U(ob, 116) == 0x0812                       # const/4 v8, 0
    struct.pack_into('<H', b, ob + 2 * 15, (110 - 15) << 8 | 0x28)
    fixsum(b); return bytes(b)

if __name__ == '__main__':
    open(sys.argv[2], 'wb').write(patch(open(sys.argv[1], 'rb').read()))
