/** Exposure. As in GCam: showing it at 0 resets it, moving it locks the exposure, the reset clears everything */
public class jsl extends jsg { public final oyn i; jsl(oyn i) { this.i = i; }
    int ev; boolean lock; public void e() { seen = false; } public void g() { seen = true; if (ev == 0) f(); }
    public void f() { lock = false; ev = 0; jry s = (jry) i.cM(); s.g = j$.util.Optional.empty(); i.a(s); T.resets++; }
    void move(int v) { if (!seen) throw new RuntimeException("not on the screen"); lock = true; ev = v; jry s = (jry) i.cM(); s.g = j$.util.Optional.of(v); i.a(s); } }
