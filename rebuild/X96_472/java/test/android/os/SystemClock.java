package android.os; public final class SystemClock { public static long elapsedRealtime() { return (long) (System.nanoTime() * Handler.FAST / 1e6); } }
