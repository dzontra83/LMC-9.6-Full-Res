import java.util.*;
/** timer: two photos one after the other and overlapping, busy threads, end after the last one, off; on this machine's /proc */
public class Run475 {
    static volatile double sink; static void busy(String n, long ms) { Thread t = new Thread(() -> { long e = System.nanoTime() + ms * 1000000; double x = 1; while (System.nanoTime() < e) x = Math.sin(x) + 1e-9; sink = x; }, n); t.start(); }
    static boolean alive() { for (Thread t : Thread.getAllStackTraces().keySet()) if (t.getName().equals("X96Timer475")) return true; return false; }
    public static void main(String[] a) throws Exception {
        int bad = 0; X96Timer475.begin(); busy("merge-1", 1300); busy("merge-2", 1300); Thread.sleep(800); X96Timer475.begin(); Thread.sleep(900); X96Timer475.done(); Thread.sleep(700); if (!alive()) bad++; X96Timer475.done(); Thread.sleep(700); if (alive()) bad++;
        int n = acquire.log.size(); for (String s : acquire.log) System.out.println(s); if (n < 4 || !acquire.log.get(1).contains("merge-# 1") || acquire.log.get(n - 1).contains("merge")) bad++;
        X96Timer475.done(); acquire.level = 0; X96Timer475.begin(); Thread.sleep(100); if (alive()) bad++; acquire.level = 1; acquire.off = "x96_timer475_off.txt"; X96Timer475.begin(); Thread.sleep(100); if (alive()) bad++; acquire.off = null;
        X96Timer475.begin(); Thread.sleep(700); if (!alive()) bad++; X96Timer475.done(); Thread.sleep(700); if (alive()) bad++; System.out.println(bad == 0 ? "ALL OK" : "WRONG " + bad); System.exit(bad);
    }
}
