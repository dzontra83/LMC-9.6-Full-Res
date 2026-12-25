package android.os; public class Handler { public Runnable r; public long d; public final boolean postDelayed(Runnable r, long d) { this.r = r; this.d = d; return true; } }
