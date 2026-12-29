package android.os; /** test stub */ public class SystemClock { public static long more; public static long elapsedRealtime() { return System.nanoTime() / 1000000 + more; } }
