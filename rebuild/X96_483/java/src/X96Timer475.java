import java.io.*;
import java.util.*;

/** X96_475: what a photo waits for. While photos are in work, one line every half second: processor time per kind of thread, GCam's large draws (counters of 239), load and clocks where the phone
 *  lets an app read them. Only with the log on. Off: x96_timer475_off.txt */
public final class X96Timer475 implements Runnable {
    private static final Object LOCK = new Object();
    private static int open; private static long until; private static Thread thread;
    private static final String[] GPU = {"/sys/class/kgsl/kgsl-3d0/gpu_busy_percentage", "/sys/class/kgsl/kgsl-3d0/gpuclk", "/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq", "/sys/kernel/gpu/gpu_busy", "/sys/kernel/gpu/gpu_clock"},
        CPU = {"/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq", "/sys/devices/system/cpu/cpu7/cpufreq/scaling_cur_freq"};

    /** a photo starts (begin150) */
    public static void begin() {
        try {
            boolean on = acquire.lvl225() != 0 && !acquire.flag154("x96_timer475_off.txt");
            synchronized (LOCK) { open = System.nanoTime() < until ? open + 1 : 1; until = System.nanoTime() + 25000000000L; if (on && thread == null) { thread = new Thread(new X96Timer475(), "X96Timer475"); thread.start(); } }
        } catch (Throwable e) { }
    }

    /** a photo is ready (exif162) */
    public static void done() { synchronized (LOCK) { if (open > 0) open--; } }

    /** is a photo in work? At most 25 s after its press, also with the log off (478) */
    static boolean busy() { synchronized (LOCK) { return open > 0 && System.nanoTime() < until; } }

    @Override public void run() {
        try {
            Map<String, long[]> a = tasks(); int[] c = counters(); long t = System.nanoTime(); String[] g = readable(GPU), f = readable(CPU);
            for (boolean last = false; !last; ) {
                Thread.sleep(500);
                synchronized (LOCK) { last = open == 0 || System.nanoTime() > until; if (last) { open = 0; thread = null; } }
                Map<String, long[]> b = tasks(); int[] d = counters(); long u = System.nanoTime(); line(a, b, c, d, u - t, g, f); a = b; c = d; t = u;
            }
        } catch (Throwable e) { synchronized (LOCK) { open = 0; if (thread == Thread.currentThread()) thread = null; } }
    }

    private static void line(Map<String, long[]> a, Map<String, long[]> b, int[] c, int[] d, long ns, String[] g, String[] f) {
        Map<String, double[]> k = new HashMap<>(); double all = 0;
        for (Map.Entry<String, long[]> e : b.entrySet()) {
            long[] o = a.get(e.getKey()); double x = (e.getValue()[0] - (o == null ? 0 : o[0])) * 1e7 / ns; if (x <= 0) continue;        // ticks of 10 ms -> cores
            String n = e.getKey().substring(e.getKey().indexOf(' ') + 1).replaceAll("[0-9]+", "#"); double[] v = k.get(n); if (v == null) k.put(n, v = new double[2]); v[0] += x; v[1]++; all += x;
        }
        StringBuilder s = new StringBuilder("X96_475 TIMER ").append(ns / 1000000).append(" ms: processor ").append(two(all)).append(" cores (");
        for (int i = 0; i < 7 && !k.isEmpty(); i++) {
            String m = null; for (String n : k.keySet()) if (m == null || k.get(n)[0] > k.get(m)[0]) m = n;
            double[] v = k.remove(m); s.append(i == 0 ? "" : ", ").append(m).append(' ').append(two(v[0])).append(v[1] > 1 ? " in " + (int) v[1] : "");
        }
        s.append(") | draws +").append(d[0] - c[0]).append(" strips +").append(d[1] - c[1]).append(" compute +").append(d[2] - c[2]).append(" | graphics ").append(g.length == 0 ? "not readable" : values(g)).append(" | clocks ").append(values(f));
        acquire.lg(s.toString());
    }

    private static String two(double x) { return String.format(Locale.US, "%.2f", x); }

    private static int[] counters() { try { return new int[] {X96Cfa187.u(26), X96Cfa187.u(28), X96Cfa187.u(29)}; } catch (Throwable e) { return new int[3]; } }

    /** "id name" -> ticks used so far */
    private static Map<String, long[]> tasks() {
        Map<String, long[]> m = new HashMap<>(); String[] l = new File("/proc/self/task").list(); if (l == null) return m; byte[] b = new byte[512];
        for (String t : l) {
            String s = read("/proc/self/task/" + t + "/stat", b); int i = s == null ? -1 : s.indexOf('('), j = s == null ? -1 : s.lastIndexOf(')'); if (i < 0 || j < i) continue;
            String[] v = s.substring(j + 2).split(" "); if (v.length > 12) try { m.put(t + " " + s.substring(i + 1, j), new long[] {Long.parseLong(v[11]) + Long.parseLong(v[12])}); } catch (NumberFormatException e) { }
        }
        return m;
    }

    private static String read(String f, byte[] b) { try (FileInputStream i = new FileInputStream(f)) { int n = i.read(b); return n <= 0 ? null : new String(b, 0, n, "ISO-8859-1").trim(); } catch (IOException e) { return null; } }

    private static String[] readable(String[] f) { List<String> l = new ArrayList<>(); for (String x : f) if (read(x, new byte[64]) != null) l.add(x); return l.toArray(new String[0]); }

    private static String values(String[] f) {
        StringBuilder s = new StringBuilder();
        for (String x : f) { String[] v = x.split("/"); s.append(s.length() == 0 ? "" : " ").append(x.contains("cpufreq") ? v[5] : v[v.length - 1]).append('=').append(read(x, new byte[64])); }
        return s.toString();
    }
}
