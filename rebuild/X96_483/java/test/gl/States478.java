import java.io.*;
import java.nio.file.*;

/** which text is used, and whether a test starts, for everything the app can find in its folder; no graphics needed */
public class States478 {
    static int bad;
    static void is(String what, String stored, String flag, int gr, int want, boolean test) throws Exception {
        File d = new File(System.getProperty("files")); for (File f : d.listFiles()) if (f.getName().endsWith(".txt")) f.delete();
        if (stored != null) Files.write(new File(d, "x96_merge478.txt").toPath(), stored.getBytes()); if (flag != null) new File(d, flag).createNewFile(); System.setProperty("gr", "" + gr);
        try (java.net.URLClassLoader l = new java.net.URLClassLoader(new java.net.URL[] {new File(System.getProperty("cls")).toURI().toURL()}, null)) {        // a new process
            java.lang.reflect.Method m = l.loadClass("X96Merge478").getDeclaredMethod("mode", int.class); m.setAccessible(true); int r = (Integer) m.invoke(null, 17 | 64 | 512), r2 = (Integer) m.invoke(null, 21), w = (r >> 6 & 1) + (r >> 7 & 1) * 2 + (r >> 9 & 1) * 4;
            java.lang.reflect.Field s = l.loadClass("X96Merge478").getDeclaredField("started"); s.setAccessible(true); boolean ran = s.getBoolean(null), ok = w == want && ran == test && (r & ~704) == 17 && (r2 & ~704) == 21 && (r2 & 704) == (r & 704); if (!ok) bad++;
            System.out.println((ok ? "ok    " : "WRONG ") + what + ": W" + w + (ran ? ", test starts" : ", no test"));
        }
    }
    public static void main(String[] a) throws Exception {
        String key = "478 " + Integer.toHexString(X96Text478.NEW.hashCode()) + " test/phone:17/A/1:user\n"; PrintStream out = System.out;
        is("first start with GR1", null, null, 3, 0, true); is("first start with GR3", null, null, 2, 0, false); for (int w = 0; w < 8; w++) is("found W" + w, key + w + "\n", null, 3, w, false);
        is("other phone software", key.replace("/A/", "/B/") + "5\n", null, 3, 0, true); is("other text", "478 0 test/phone:17/A/1:user\n5\n", null, 3, 0, true); is("ended once in the middle", key + "running 1\n", null, 3, 0, true);
        is("ended twice", key + "running 2\n", null, 3, 0, true); is("ended three times", key + "running 3\n", null, 3, 0, false); is("file cut off", key, null, 3, 0, false); is("empty file", "", null, 3, 0, true);
        is("found W5, old text wanted", key + "5\n", "x96_fastmerge477_off.txt", 3, 0, false); is("found W5, W2 wanted", key + "5\n", "x96_merge478_2.txt", 3, 2, false); is("W7 wanted, no test yet", null, "x96_merge478_7.txt", 3, 7, false); is("found W5, test wanted", key + "5\n", "x96_mergetest478_on.txt", 3, 5, true);
        System.out.println(bad + " wrong"); System.exit(bad);
    }
}
