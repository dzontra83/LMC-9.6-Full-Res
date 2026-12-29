import java.lang.reflect.Field; import java.nio.file.*;
/** the real class and the real C code (built for this machine) through the real JNI: raw RGB in, raw RGB out.   See run029.sh */
public class Run029 {
    public static void main(String[] a) throws Exception {
        Field f = sun.misc.Unsafe.class.getDeclaredField("theUnsafe"); f.setAccessible(true); sun.misc.Unsafe u = (sun.misc.Unsafe) f.get(null); byte[] b = Files.readAllBytes(Paths.get(a[0])); int w = Integer.parseInt(a[2]), h = Integer.parseInt(a[3]), o = sun.misc.Unsafe.ARRAY_BYTE_BASE_OFFSET; long p = u.allocateMemory(b.length); byte[] c = new byte[b.length];
        int bad = 0; String[] n = {"night", "daylight", "off file", "planes", "12 MP", "night again, called with a stop signal"};
        for (int i = 0; i < 6; i++) {
            u.copyMemory(b, o, null, p, b.length); acquire.light = i == 1 ? 1000000000L : 17000000000L; acquire.off = i == 2; if (i == 5) Thread.currentThread().interrupt();
            X96Dark029.go(p, w, i == 4 ? 4000 : h, 3, w * 3, 1, i == 3 ? 1 : 3); boolean cut = Thread.interrupted(); u.copyMemory(null, p, c, o, b.length); boolean same = java.util.Arrays.equals(b, c), want = i > 0 && i < 5; if (i == 0) Files.write(Paths.get(a[1]), c); if (i == 5) want |= !java.util.Arrays.equals(c, Files.readAllBytes(Paths.get(a[1]))) || !cut;
            System.out.println((same == want ? "ok    " : "WRONG ") + n[i] + (same ? ": photo as it was" : ": changed")); bad += same == want ? 0 : 1;
        }
        System.out.println(bad == 0 ? "ALL OK" : "WRONG: " + bad); System.exit(bad);
    }
}
