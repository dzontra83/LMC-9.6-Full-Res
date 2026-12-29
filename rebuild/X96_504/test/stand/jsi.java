/** Brightness (with Shadows) */
public class jsi extends jsg { public final oyn k; jsi(oyn k) { this.k = k; } public void e() { seen = false; } public void g() { seen = true; }
    public void f() { jry s = (jry) k.cM(); s.b = s.c = j$.util.Optional.empty(); k.a(s); T.resets++; }
    void move(float v) { if (!seen) throw new RuntimeException("not on the screen"); jry s = (jry) k.cM(); s.b = j$.util.Optional.of(v); s.c = j$.util.Optional.of(0f); k.a(s); } }
