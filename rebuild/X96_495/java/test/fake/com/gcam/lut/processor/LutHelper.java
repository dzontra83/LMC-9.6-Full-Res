package com.gcam.lut.processor;
import java.io.*; import java.nio.file.*;
/** does what LMC's does with the files: temp_ beside the photo, photo deleted, temp_ renamed. fail: how many times it goes wrong first, and how */
public class LutHelper {
    public static int fail, calls, ms; public static String how = "";
    public static boolean applyLutToFile(android.content.Context c, String image, String lut, int way, float part) {
        calls++; File f = new File(image), t = new File(f.getParent(), "temp_" + f.getName());
        try {
            Thread.sleep(ms); Files.write(t.toPath(), ("LUT " + part + " " + way + " of " + new String(Files.readAllBytes(f.toPath()))).getBytes());
            if (fail > 0) { fail--; if (how.equals("memory")) throw new OutOfMemoryError("bitmap"); t.delete(); return false; }
            f.delete(); t.renameTo(f); return true;
        } catch (Exception e) { throw new RuntimeException(e); }
    }
}
