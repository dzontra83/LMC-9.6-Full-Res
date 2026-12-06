import math, struct
def gen(name, pts):
    """Python source for a static (J)F method: piecewise linear in log10(T) through pts [(T, ev)], clamped."""
    def dw(r, v): u = struct.unpack('<4H', struct.pack('<d', v)); return "a.raw(0x18 | %d << 8, %d, %d, %d, %d)" % ((r,) + u)
    def ret(v):
        if v == 0: return "a.c4(4, 0); a.raw(0x0f | 4 << 8)"
        u = struct.unpack('<2H', struct.pack('<f', v)); return "a.raw(0x14 | 4 << 8, %d, %d); a.raw(0x0f | 4 << 8)" % u
    CMP = "a.raw(0x30 | 4 << 8, 0 | 2 << 8)"
    xs = [(math.log10(t), e) for t, e in pts]
    L = ["    a = A(); a.raw(0x86 | 0 << 8 | 6 << 12); a.inv(0x71, g.M('Ljava/lang/Math;', 'log10', '(D)D'), [0, 1]); a.mrw(0)"]
    L.append("    %s; %s; a.b21(0x3c, 4, '%s1'); %s" % (dw(2, xs[0][0]), CMP, name, ret(xs[0][1])))
    for i in range(1, len(xs)):
        (x0, y0), (x1, y1) = xs[i - 1], xs[i]
        nxt = "a.b21(0x3b, 4, '%s%d')" % (name, i + 1)
        if y1 == y0: body = ret(y0)
        else:
            k = (y1 - y0) / (x1 - x0); c = y0 - k * x0
            body = "%s; a.raw(0xad | 2 << 8, 2 | 0 << 8); %s; a.raw(0xab | 2 << 8, 2 | 4 << 8); a.raw(0x8c | 4 << 8 | 2 << 12); a.raw(0x0f | 4 << 8)" % (dw(2, k), dw(4, c))
        L.append("    a.L('%s%d'); %s; %s; %s; %s" % (name, i, dw(2, x1), CMP, nxt, body))
    L.append("    a.L('%s%d'); %s; code_%s = (8, 2, 2, a.done())" % (name, len(xs), ret(xs[-1][1]), name))
    return '\n'.join(L) + '\n'

