package android.os;
import java.util.*;
/** Virtual-time main thread. */
public class Handler {
    static class M { long at, n; Runnable r; }
    static final PriorityQueue<M> q = new PriorityQueue<>((a, b) -> a.at != b.at ? Long.compare(a.at, b.at) : Long.compare(a.n, b.n));
    static long seq;
    public Handler(Looper l) { }
    public boolean post(Runnable r) { return postDelayed(r, 0); }
    public boolean postDelayed(Runnable r, long d) { M m = new M(); m.at = SystemClock.t + d; m.n = seq++; m.r = r; q.add(m); return true; }
    public static void advance(long ms) {
        long end = SystemClock.t + ms;
        while (!q.isEmpty() && q.peek().at <= end) { M m = q.poll(); SystemClock.t = Math.max(SystemClock.t, m.at); m.r.run(); }
        SystemClock.t = end;
    }
}
