package android.os;
import java.util.*;
/** the main thread: steps in the order of their time, then of their coming */
public class Handler {
    static class M { long t, n; Runnable r; }
    static long n; public static final PriorityQueue<M> Q = new PriorityQueue<>((a, b) -> a.t != b.t ? Long.compare(a.t, b.t) : Long.compare(a.n, b.n));
    public Handler(Looper l) { if (l != Looper.M) throw new RuntimeException("not the main thread"); }
    public final boolean postDelayed(Runnable r, long ms) { M m = new M(); m.t = SystemClock.now + ms; m.n = n++; m.r = r; Q.add(m); return true; }
    public static void pass(long ms) { long e = SystemClock.now + ms; while (!Q.isEmpty() && Q.peek().t <= e) { M m = Q.poll(); SystemClock.now = Math.max(SystemClock.now, m.t); m.r.run(); } SystemClock.now = e; }
}
