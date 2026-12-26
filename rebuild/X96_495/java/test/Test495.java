import java.io.*; import java.nio.file.*;
import com.gcam.lut.processor.LutHelper;
public class Test495 {
    static int bad; static File dir; static void ok(String s, boolean b) { if (!b) bad++; System.out.println((b ? "ok     " : "WRONG  ") + s); }
    static String text(File f) throws Exception { return new String(Files.readAllBytes(f.toPath())); }
    /** GCam: the photo is written under another name and gets its own after ms; -1 never */
    static File photo(String n, int ms) throws Exception { File p = new File(dir, ".pending-" + n), f = new File(dir, n); Files.write(p.toPath(), "photo".getBytes()); if (ms == 0) p.renameTo(f); if (ms > 0) new Thread(() -> { try { Thread.sleep(ms); } catch (Exception e) { } p.renameTo(f); }).start(); return f; }
    static String last() { return acquire.log.isEmpty() ? "" : acquire.log.get(acquire.log.size() - 1); }
    static boolean run(File f, File lut) { return X96Saved495.ready(f.getPath()) && X96Saved495.apply(null, f.getPath(), lut.getPath(), 1, 0.9f); }
    public static void main(String[] a) throws Exception {
        dir = Files.createTempDirectory("t495").toFile(); File lut = new File(dir, "a.cube"); Files.write(lut.toPath(), "x".getBytes()); X96Saved495.PAUSE = 60; LutHelper.ms = 5;
        ok("on", X96Saved495.on());
        for (int ms : new int[] {0, 52, 290, 700, 3000}) { File f = photo("p" + ms + ".jpg", ms); boolean r = run(f, lut); ok("name there after " + ms + " ms: LUT in, " + last(), r && text(f).equals("LUT 0.9 1 of photo")); }
        File f = photo("same.jpg", 0); long s = System.currentTimeMillis() / 1000 + 5; f.setLastModified(s * 1000 + 300); run(f, lut); ok("changed second always goes up: +" + (f.lastModified() / 1000 - s), f.lastModified() / 1000 == s + 1 && last().contains("+ 1 s"));
        f = photo("old.jpg", 0); f.setLastModified(1000000000000L); run(f, lut); ok("an older photo keeps the time of the LUT step", Math.abs(f.lastModified() - System.currentTimeMillis()) < 3000 && !last().contains("changed time"));
        LutHelper.fail = 1; LutHelper.calls = 0; f = photo("once.jpg", 0); ok("step fails once: " + run(f, lut) + ", " + last(), text(f).startsWith("LUT") && LutHelper.calls == 2 && last().contains("try 2"));
        LutHelper.fail = 2; LutHelper.how = "memory"; LutHelper.calls = 0; f = photo("memory.jpg", 0); ok("out of memory twice: " + run(f, lut) + ", " + last(), text(f).startsWith("LUT") && LutHelper.calls == 3);
        LutHelper.fail = 9; LutHelper.calls = 0; f = photo("never.jpg", 0); boolean r = run(f, lut); ok("fails always: 3 tries, photo kept, no temp file: " + last(), !r && LutHelper.calls == 3 && text(f).equals("photo") && !new File(dir, "temp_never.jpg").exists()); LutHelper.how = "";
        LutHelper.calls = 0; f = photo("nolut.jpg", 0); r = run(f, new File(dir, "none.cube")); ok("LUT file missing: one try, photo kept", !r && LutHelper.calls == 1 && text(f).equals("photo")); LutHelper.fail = 0;
        X96Saved495.STEPS = 8; f = photo("gone.jpg", -1); r = run(f, lut); ok("photo cancelled: gives up, " + last(), !r && last().contains("never came")); X96Saved495.STEPS = 800;
        File g = photo("stop.jpg", -1); boolean[] q = {true, false}; Thread t = new Thread(() -> { q[0] = X96Saved495.ready(g.getPath()); q[1] = Thread.currentThread().isInterrupted(); }); t.start(); Thread.sleep(80); t.interrupt(); t.join(2000); ok("interrupted: stops at once", !q[0] && q[1] && !t.isAlive());
        File[] m = new File[8]; Thread[] w = new Thread[8]; for (int i = 0; i < 8; i++) { m[i] = photo("m" + i + ".jpg", 100 * i); int k = i; w[i] = new Thread(() -> run(m[k], lut)); w[i].start(); } int in = 0; for (int i = 0; i < 8; i++) { w[i].join(); if (text(m[i]).startsWith("LUT")) in++; } ok("8 photos at once: " + in + " with LUT", in == 8);
        java.lang.reflect.Field o = X96Saved495.class.getDeclaredField("off"); o.setAccessible(true); o.set(null, null); acquire.off = true; int n = acquire.log.size(); LutHelper.calls = 0; LutHelper.fail = 1; f = photo("off.jpg", 0); r = X96Saved495.apply(null, f.getPath(), lut.getPath(), 1, 0.9f); ok("off file: LMC's own wait, one try, no log", !X96Saved495.on() && !r && LutHelper.calls == 1 && acquire.log.size() == n);
        for (File x : dir.listFiles()) x.delete(); dir.delete(); System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad);
    }
}
