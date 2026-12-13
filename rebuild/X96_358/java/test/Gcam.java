import java.util.*;
/** Copies of the GCam classes the helper touches (names, fields and behaviour from the dex). */
class jjx { final nka v = new nka(); trv ay = new trv(v); }
class jjw { public final jjx a; jjw(jjx x) { a = x; } void e(float p) { a.ay.h((int) (p * 100f)); } }
class kbl { private Object a; kbl(Object l) { a = l; } }
class jkt { }
class kmq { public Object b; }
class ktm { public final kmq a = new kmq(); public final java.util.concurrent.atomic.AtomicBoolean c = new java.util.concurrent.atomic.AtomicBoolean(true); jjw l; }
class ktl { public final ktm b; ktl(ktm m) { b = m; } }
class ktk {
    final ktm a; private int d = 1, e = 0; boolean started;
    ktk(ktm m) { a = m; }
    public final synchronized void e(int n) { if (n <= 0) throw new IllegalArgumentException(); d = n; }
    public final void h() { if (!started) { started = true; a.l.e(0); } }
    public final void a(Object v) { h(); if (!a.c.get()) return; e++; if (e > d) throw new IllegalStateException("over 100 %"); float p = (float) e / d; if (p == 1f) a.c.set(false); a.l.e(p); }
    public final void b() { while (a.c.get() && e < d) a(null); }
}
class ktn { }
/** The ring view. o: 1 idle, 2 fading in, 4 drawn, 3 fading out (167 ms, or cancelled by the next call). */
class nka extends android.view.View {
    List<String> log = new ArrayList<>(); int shown = -1; private int o = 1; private int gen;
    private void later(int state) { int g = ++gen; new android.os.Handler(null).postDelayed(() -> { if (g == gen) { o = state; if (state == 1) shown = -1; } }, 167); }
    public final void c(int p) {
        if (p < shown && p != 0) throw new IllegalStateException("ring went back " + shown + " -> " + p);
        shown = p; log.add((android.os.SystemClock.t % 100000) + ":" + p);
        if (p == 0) { o = 2; later(4); } else { gen++; o = 4; if (p >= 100) b(); }
    }
    public final void b() { o = 3; later(1); log.add((android.os.SystemClock.t % 100000) + ":out"); }
    boolean visible() { return o != 1; }
}
class trv { final nka v; trv(nka n) { v = n; } public final void h(int p) { v.c(p); } public final void c() { v.b(); } }
