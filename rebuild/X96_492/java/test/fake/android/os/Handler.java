package android.os;
public class Handler { final Looper l; public Handler(Looper l) { this.l = l; }
    public final boolean post(Runnable r) { l.add(r, SystemClock.elapsedRealtime(), false); return true; } public final boolean postAtFrontOfQueue(Runnable r) { l.add(r, 0, true); return true; } public final boolean postDelayed(Runnable r, long d) { l.add(r, SystemClock.elapsedRealtime() + d, false); return true; } }
