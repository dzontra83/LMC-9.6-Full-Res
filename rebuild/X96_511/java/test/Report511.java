import java.nio.*; import java.nio.file.*; import java.util.*; import android.util.Pair;
/** java Report511 PHOTO.jpg ...   GCam's report out of real photos */
public class Report511 {
    public static void main(String[] a) throws Exception {
        for (String f : a) { byte[] b = Files.readAllBytes(Paths.get(f)); long t = System.nanoTime(); List<String> l = X96Big508.report(b); System.out.println("== " + Paths.get(f).getFileName() + " " + (System.nanoTime() - t) / 1000000 + " ms"); for (String s : l) System.out.println("   " + s); }
    }
}
