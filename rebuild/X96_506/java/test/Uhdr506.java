import java.io.*;
import java.nio.file.*;
import java.util.*;

/** real Ultra HDR photos of GCam (P.jpg) and the same picture written anew with a LUT (P.lut, by test506.py): the step on copies of them, then with broken files, with a full disk, without a map */
public class Uhdr506 {
    static int bad; static void ok(boolean c, String s) { if (!c) { bad++; System.out.println("WRONG " + s); } }
    static byte[] all(File f) throws IOException { return Files.readAllBytes(f.toPath()); }
    static int find(byte[] a, byte[] b, int from) { l: for (int i = from; i + b.length <= a.length; i++) { for (int k = 0; k < b.length; k++) if (a[i + k] != b[k]) continue l; return i; } return -1; }

    public static void main(String[] a) throws Exception {
        File dir = new File(a[0]), full = a.length > 1 ? new File(a[1]) : null; Random r = new Random(506); int n = 0;
        File[] photos = dir.listFiles((d, s) -> s.endsWith(".jpg")); Arrays.sort(photos);
        for (File p : photos) {
            File l = new File(dir, p.getName().replace(".jpg", ".lut")), o = new File(dir, p.getName().replace(".jpg", ".out")); byte[] lut = all(l), src = all(p);
            Files.copy(l.toPath(), o.toPath(), StandardCopyOption.REPLACE_EXISTING); long t = System.nanoTime(); X96Uhdr506.keep(p, o); t = (System.nanoTime() - t) / 1000000; byte[] out = all(o); System.out.println(p.getName() + ": " + acquire.last + "; " + lut.length + " -> " + out.length + " bytes, here " + t + " ms");
            ok(acquire.last.contains("keeps its UHDR") && out.length > lut.length + 100000, "not done"); ok(Arrays.equals(src, all(p)), "the photo was touched");
            // again on a finished one: nothing; off file: nothing; a photo without a map: nothing, no line in the log
            X96Uhdr506.keep(p, o); ok(Arrays.equals(out, all(o)) && acquire.last.contains("its own gain map"), "second time"); acquire.last = ""; File q = new File(dir, "q"); Files.write(q.toPath(), lut); acquire.off = true; X96Uhdr506.keep(p, q); acquire.off = false; ok(Arrays.equals(lut, all(q)) && acquire.last.isEmpty(), "off file"); X96Uhdr506.keep(l, q); ok(Arrays.equals(lut, all(q)) && acquire.last.isEmpty(), "photo without a map: " + acquire.last);
            // the note parts of both files with wrong bytes, files cut short: never a crash, and the new file is either untouched or has the whole picture in it
            int head = find(src, "MPF\0".getBytes("ISO-8859-1"), 0) + 400; File s = new File(dir, "s");
            if (n++ == 0) for (int i = 0; i < 400; i++) {
                byte[] x = src.clone(), y = lut.clone(); int w = i % 4; if (w == 0) for (int k = 0; k < 3; k++) x[r.nextInt(head)] = (byte) r.nextInt(256); if (w == 1) for (int k = 0; k < 6; k++) { int m = head - 400 + r.nextInt(88); x[m] = (byte) r.nextInt(256); } if (w == 2) for (int k = 0; k < 2; k++) y[r.nextInt(700)] = (byte) r.nextInt(256); if (w == 3) x = Arrays.copyOf(x, r.nextInt(x.length));
                Files.write(s.toPath(), x); Files.write(q.toPath(), y); String e = null; try { X96Uhdr506.keep(s, q); } catch (Throwable z) { e = z.toString(); } byte[] z = all(q); ok(e == null, "crash " + i + " " + e);
                if (!Arrays.equals(y, z)) { int add = 0, same = 0; while (same < y.length && y[same] == z[same]) same++; int m = find(z, Arrays.copyOfRange(y, same, Math.min(y.length, same + 4000)), same); ok(m > same && Arrays.equals(Arrays.copyOfRange(y, same, y.length), Arrays.copyOfRange(z, m, m + y.length - same)), "picture damaged " + i + " (" + w + ")"); }
            }
            q.delete(); s.delete();
            // other size: a frame of the watermark
            byte[] y = lut.clone(); for (int i = 2; ; ) { int m = y[i + 1] & 255, k = (y[i + 2] & 255) << 8 | y[i + 3] & 255; if (m == 0xc0 || m == 0xc2) { y[i + 5] += 1; break; } i += 2 + k; } Files.write(q.toPath(), y); X96Uhdr506.keep(p, q); ok(Arrays.equals(y, all(q)) && acquire.last.contains("other picture size"), "watermark frame: " + acquire.last); q.delete();
            // no room on the disk: the new file as it was
            if (full != null) { File g = new File(full, "g"); Files.write(g.toPath(), lut); File fill = new File(full, "fill"); try (OutputStream f = new FileOutputStream(fill)) { byte[] b = new byte[65536]; while (true) f.write(b); } catch (IOException e) { } X96Uhdr506.keep(p, g); ok(Arrays.equals(lut, all(g)) && acquire.last.contains("without UHDR"), "disk full: " + acquire.last); System.out.println("   disk full: " + acquire.last); fill.delete(); g.delete(); }
        }
        ok(n > 0, "no photos"); System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}
