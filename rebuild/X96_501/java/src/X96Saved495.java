import com.gcam.lut.processor.LutHelper;
import java.io.File;

/** X96_495. The LUT gets into every saved photo, also when the gallery is opened before the photo is ready.
 *  LMC starts its LUT step just BEFORE GCam gives the photo file its final name, waits 0.3 s for that name and then leaves the photo without LUT. Normally the name is there after 0.05 s; while another app
 *  is starting on top it can take longer. Here: wait as long as it takes (20 s at most), try again when the step fails, and give the photo a new "changed" second, so a gallery that already shows the photo
 *  without LUT loads it again (galleries keep pictures by id and changed second). One log line for each photo. */
public final class X96Saved495 {
    static final String OFF = "x96_lutsave495_off.txt";
    static int STEP = 25, STEPS = 800, PAUSE = 1000;                       // ms, steps, ms. Counted in steps, not by the clock: a phone that freezes the app in the background stops the saving too
    private static final ThreadLocal<Long> waited = new ThreadLocal<>(); private static Boolean off;

    private static boolean off() { Boolean b = off; if (b == null) off = b = acquire.flag154(OFF); return b; }
    private static void say(String s) { try { acquire.lg("X96_495 " + s); } catch (Throwable t) { } }
    private static long ms() { return System.nanoTime() / 1000000; }

    /** asked first by MyLutProcessor.awaitFileReady: true = ready answers, false = LMC's own 0.3 s */
    public static boolean on() { return !off(); }

    public static boolean ready(String path) {
        File f = new File(path); long t = ms(); waited.remove();
        for (int n = 0; ; n++) {
            if (f.length() > 0) { waited.set(ms() - t); return true; }     // length 0 = not there
            if (n >= STEPS) { say("the file " + f.getName() + " never came, " + (ms() - t) + " ms"); return false; }
            try { Thread.sleep(STEP); } catch (InterruptedException e) { Thread.currentThread().interrupt(); return false; }
        }
    }

    /** in place of LutHelper.applyLutToFile in MyLutProcessor.run; the scan for the gallery follows there */
    public static boolean apply(android.content.Context c, String path, String lut, int way, float part) {
        X96Report501.say(path);                                                 // X96_501: into the log, the LUT step loses it
        if (off()) return LutHelper.applyLutToFile(c, path, lut, way, part);
        File f = new File(path); Long w = waited.get(); waited.remove();
        for (int n = 1; ; n++) {
            long t = ms(), old = f.lastModified() / 1000; boolean ok = false; String why = "LMC says no";
            try { ok = LutHelper.applyLutToFile(c, path, lut, way, part); } catch (Throwable e) { why = e.toString(); }
            if (ok) {
                boolean same = f.lastModified() / 1000 <= old, moved = same && f.setLastModified((old + 1) * 1000);
                say("LUT is in " + f.getName() + ": file there after " + (w == null ? "?" : w) + " ms, LUT took " + (ms() - t) + " ms" + (n > 1 ? ", try " + n : "") + (moved ? ", changed time + 1 s" : same ? ", changed time stays" : "")); return true;
            }
            boolean there = f.length() > 0, last = n >= 3 || !there || !new File(lut).exists(); say("LUT is NOT in " + f.getName() + ", try " + n + (there ? "" : ", the photo file is gone") + ": " + why + (last ? "" : ", again in " + PAUSE + " ms"));
            if (last) { if (there) new File(f.getParent(), "temp_" + f.getName()).delete(); return false; }
            try { Thread.sleep(PAUSE); } catch (InterruptedException e) { Thread.currentThread().interrupt(); return false; }
        }
    }
}
