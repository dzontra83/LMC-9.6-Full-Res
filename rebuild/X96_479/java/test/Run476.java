import java.lang.reflect.*; import java.nio.*; import java.nio.channels.*; import java.nio.file.*; import java.util.*;

/** The library file is mapped privately, as on the phone; X96Fast476 has to find it, check it and write.   Run476 libgcastartup.so */
public class Run476 {
    static sun.misc.Unsafe U; static long base; static MappedByteBuffer keep; static int bad;
    static void again() throws Exception { Field d = X96Fast476.class.getDeclaredField("decided"); d.setAccessible(true); d.setBoolean(null, false); acquire.log = null; }
    static byte[] mem(int at, int n) { byte[] b = new byte[n]; for (int i = 0; i < n; i++) b[i] = U.getByte(base + at + i); return b; }
    static void put(int at, byte[] b) { for (int i = 0; i < b.length; i++) U.putByte(base + at + i, b[i]); }
    static void check(String what, boolean ok) { if (!ok) bad++; System.out.println((ok ? "ok     " : "WRONG  ") + what + " | " + acquire.log); }
    public static void main(String[] a) throws Exception {
        Field u = sun.misc.Unsafe.class.getDeclaredField("theUnsafe"); u.setAccessible(true); U = acquire.U = (sun.misc.Unsafe) u.get(null);
        Path d = Files.createTempDirectory("r476"), lib = d.resolve("libgcastartup.so"); Files.copy(Path.of(a[0]), lib); int S = X96Fast476.SITE, N = 240;
        again(); X96Fast476.go(); check("library not loaded yet: silent, decided later", acquire.log == null);
        try (FileChannel c = FileChannel.open(lib, StandardOpenOption.READ, StandardOpenOption.WRITE)) { keep = c.map(FileChannel.MapMode.PRIVATE, 0, 0x5fbaa00); }
        Field f = Buffer.class.getDeclaredField("address"); base = U.getLong(keep, U.objectFieldOffset(f)); byte[] page = mem(S - 0xa88, 0x1000), own = mem(S, N), code = X96Clean473.hex(X96Fast476.CODE);
        long t = System.nanoTime(); X96Fast476.go(); t = System.nanoTime() - t; byte[] want = page.clone(); System.arraycopy(code, 0, want, 0xa88, N);
        check("written, nothing else in the page, " + t / 1000000 + " ms", code.length == N && Arrays.equals(mem(S - 0xa88, 0x1000), want) && acquire.log.contains("straight"));
        acquire.log = null; X96Fast476.go(); check("only once", acquire.log == null);
        put(S, own); again(); acquire.off476 = true; X96Fast476.go(); check("off file", Arrays.equals(mem(S, N), own)); acquire.off476 = false; X96Fast476.go(); check("off file taken away later: only after a restart", Arrays.equals(mem(S, N), own));
        put(S + 8, new byte[] {1, 2, 3, 4}); byte[] odd = mem(S, N); again(); X96Fast476.go(); check("someone else has written there", Arrays.equals(mem(S, N), odd)); put(S, own);
        Field r = X96Fast476.class.getDeclaredField("USED"); r.setAccessible(true); Random R = new Random(1);
        for (String[] x : (String[][]) r.get(null)) {
            int at = Integer.parseInt(x[1], 16) + R.nextInt(Integer.parseInt(x[2])); byte[] o = mem(at, 1), n = {(byte) (o[0] ^ 1 << R.nextInt(8))};
            try (FileChannel c = FileChannel.open(lib, StandardOpenOption.WRITE)) { c.write(ByteBuffer.wrap(n), at); } put(at, n); byte[] was = mem(S, N);
            again(); X96Fast476.go(); check("other library", Arrays.equals(mem(S, N), was) && acquire.log.contains("different in this library"));
            try (FileChannel c = FileChannel.open(lib, StandardOpenOption.WRITE)) { c.write(ByteBuffer.wrap(o), at); } put(at, o);
        }
        again(); X96Fast476.go(); check("and the right one again", Arrays.equals(mem(S, N), code)); Files.delete(lib); Files.delete(d);
        System.out.println(bad == 0 ? "ALL OK" : "WRONG " + bad); System.exit(bad == 0 ? 0 : 1);
    }
}
