import java.io.*;
import java.nio.file.*;

/** X96Merge478 on this computer's graphics driver (Mesa), as the app runs it: folder "files" holds libgcastartup.so and the switch files. Arguments: what is expected, "W3" or "fast" (any but 0) or "W0" */
public class Run478 {
    public static void main(String[] a) throws Exception {
        acquire.sq217(); int before = acquire.mode;
        for (Thread t : Thread.getAllStackTraces().keySet()) if (t.getName().equals("X96Merge478")) t.join();
        int m = acquire.mode, w = (m >> 6 & 1) + (m >> 7 & 1) * 2 + (m >> 9 & 1) * 4; File f = new File(System.getProperty("files"), "x96_merge478.txt");
        System.out.println("mode before " + before + ", after " + m + " = W" + w + "; stored: " + (f.exists() ? new String(Files.readAllBytes(f.toPath())).replace("\n", " / ") : "nothing"));
        boolean ok = (m & ~(64 | 128 | 512)) == 17 && (a[0].equals("fast") ? w > 0 : a[0].equals("W" + w)); System.out.println(ok ? "as expected" : "NOT AS EXPECTED: " + a[0]); System.exit(ok ? 0 : 1);
    }
}
