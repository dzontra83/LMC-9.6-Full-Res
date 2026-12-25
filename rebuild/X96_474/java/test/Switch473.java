import java.io.*; import java.lang.reflect.*; import java.nio.*; import java.nio.channels.*; import java.nio.file.*; import java.util.*;
import com.RamPatcher; import mod.Fix.Pref;

/** Real memory: the library file is mapped privately (it shows up in /proc/self/maps as on the phone), LMC's own patcher writes into it.
 *  After any order of lenses every byte the patcher can reach must be the same as after a fresh start of the app on that lens.   Switch473 lib.so settings.xml rounds */
public class Switch473 {
    static final String[] LENS = {"", "_2", "_3", "_4"};
    static TreeMap<Integer, Integer> touched = new TreeMap<>();
    static long base; static sun.misc.Unsafe U; static Random R = new Random(473); static String log;

    static void map(Path lib) throws Exception {
        try (FileChannel c = FileChannel.open(lib, StandardOpenOption.READ, StandardOpenOption.WRITE)) { keep = c.map(FileChannel.MapMode.PRIVATE, 0, 0x5fbaa00); }
        Field f = Buffer.class.getDeclaredField("address"); base = U.getLong(keep, U.objectFieldOffset(f)); RamPatcher.BASE = base;
    }
    static MappedByteBuffer keep;
    static void lens(String profile, String l) { mod.lens.LensValue.lens = profile + l; }
    static Map<Integer, Byte> snap() { Map<Integer, Byte> m = new TreeMap<>(); for (var e : touched.entrySet()) for (int i = 0; i < e.getValue(); i++) m.put(e.getKey() + i, U.getByte(base + e.getKey() + i)); return m; }
    static void fresh(byte[] file) { for (var e : touched.entrySet()) for (int i = 0; i < e.getValue(); i++) U.putByte(base + e.getKey() + i, file[e.getKey() + i]); }
    static void start() throws Exception { mod.add.bento_always_on = Pref.MenuValue(mod.lens.LensValue.SetLensKeyValue("bento_always_on_key")); new RamPatcher(0); }

    static Map<String, String> xml(String f) throws Exception {
        Map<String, String> m = new HashMap<>(); var k = java.util.regex.Pattern.compile("<string name=\"([^\"]+)\">([^<]*)<").matcher(Files.readString(Path.of(f), java.nio.charset.StandardCharsets.ISO_8859_1));
        while (k.find()) m.put(k.group(1), k.group(2)); return m;
    }
    /** settings that nobody has: every kind of value on some lenses, missing / empty / 0 on others */
    static Map<String, String> wild(Map<String, String> his, List<String> keys) {
        Map<String, String> m = new HashMap<>(R.nextInt(3) == 0 ? his : Map.of());
        for (String p : new String[] {"", "_p2"}) for (String l : LENS) {
            for (int i = R.nextInt(40); i > 0; i--) m.put(keys.get(R.nextInt(keys.size())) + p + l, switch (R.nextInt(8)) { case 0 -> ""; case 1 -> "0"; case 2 -> "0x" + hex(4); case 3 -> hex(8); case 4 -> "1"; default -> hex(4); });
            for (String k : new String[] {"lib_unlimitedpayload_key", "pref_jpg_quality_key", "lib_ultrashort_key", "pref_resampling_method_key", "lib_curve_key", "lib_gamma_key", "lib_merge3_sabre_fix_key"})
                if (R.nextInt(3) == 0) m.put(k + p + l, "" + (R.nextInt(4) - 1));
            for (int i = 1; i <= 3; i++) if (R.nextInt(3) == 0) {
                m.put("pref_lib_enable_manual_patcher_session_key" + i + p + l, "" + R.nextInt(2)); m.put("pref_lib_input_patcher_address_key" + i + p + l, String.format(R.nextBoolean() ? "%08X" : "0x%X", 0x2000000 + 64 * R.nextInt(5)));
                m.put("pref_lib_input_patcher_value_key" + i + p + l, R.nextInt(5) == 0 ? "" : hex(4 * (1 + R.nextInt(3))));
            }
        }
        if (R.nextInt(3) == 0) m.put("pref_mode_ldr_enabled", "1");
        if (R.nextInt(3) == 0) { m.put("pref_patcher_pro_enabled", "1"); for (int i = 0; i < 8; i++) m.put(keys.get(R.nextInt(keys.size())) + "_pro", hex(4)); }
        if (R.nextInt(3) == 0) m.put("lib_BentoEnabled_key" + LENS[R.nextInt(4)], hex(4));
        if (R.nextInt(3) == 0) for (String l : LENS) if (R.nextInt(2) == 0) m.put("bento_always_on_key" + l, "" + R.nextInt(2));
        return m;
    }
    static String hex(int n) { byte[] b = new byte[n]; R.nextBytes(b); StringBuilder s = new StringBuilder(); for (byte x : b) s.append(String.format("%02X", x)); return s.toString(); }

    public static void main(String[] a) throws Exception {
        Field f = sun.misc.Unsafe.class.getDeclaredField("theUnsafe"); f.setAccessible(true); U = (sun.misc.Unsafe) f.get(null); acquire.U = RamPatcher.U = U;
        Path lib = Files.createTempDirectory("lib473").resolve("libgcastartup.so"); Files.copy(Path.of(a[0]), lib); byte[] file = Files.readAllBytes(lib); map(lib);
        for (Field x : Class.forName("com.RamPatcher$1").getDeclaredFields()) if (x.getName().startsWith("adr_")) { x.setAccessible(true); touched.merge(x.getInt(null), 16, Math::max); }
        touched.put((int) at("adr_StartTone"), 136); touched.put((int) at("adr_StartGamma"), 264); touched.put(0x2000000, 64 * 6); touched.put(0x05DE3938, 16); touched.put(0x0554C4F0, 16);
        Map<String, String> his = xml(a[1]); List<String> keys = new ArrayList<>(); RamPatcher.names = keys; Pref.set = new HashMap<>(); lens("", ""); new RamPatcher(1).PatchOneSuffix("#"); RamPatcher.names = null;
        int n = Integer.parseInt(a[2]), bad = 0, badOld = 0, moved = 0, sw = 0; long worst = 0;
        for (int r = 0; r <= n; r++) {
            Pref.set = r == 0 ? his : wild(his, keys);
            for (boolean off : new boolean[] {false, true}) for (String p : new String[] {"", "_p2"}) {
                acquire.off = off; Map<String, Map<Integer, Byte>> want = new HashMap<>();
                for (String l : LENS) { fresh(file); lens(p, l); start(); new RamPatcher(1); want.put(l, snap()); }
                fresh(file); lens(p, LENS[r % 4]); start(); new RamPatcher(1);
                int now = r % 4;
                for (int i = 0; i < 9; i++) {
                    int to = i == 8 ? 0 : (now + 1 + R.nextInt(3)) % 4; now = to; lens(p, LENS[to]); acquire.log = null; long t = System.nanoTime(); X96Clean473.UpdateData(new pnu() { public Object o(android.hardware.camera2.CameraCharacteristics.Key k) { return 1; } });
                    t = System.nanoTime() - t; if (r > 3) worst = Math.max(worst, t); sw++;
                    if (!off) { if (acquire.log == null || !acquire.log.startsWith("X96_473 lens")) { bad++; System.out.println("LOG " + acquire.log); } else if (!acquire.log.contains(": 0 value(s)")) moved++; if (acquire.log != null && acquire.log.contains("NOT")) bad++; }
                    Map<Integer, Byte> g = snap(), w = want.get(LENS[to]); if (g.equals(w)) continue;
                    if (off) { badOld++; continue; }
                    if (bad++ < 5) for (int x : g.keySet()) if (!g.get(x).equals(w.get(x))) { System.out.printf("WRONG round %d lens %s%s at %x: %02x, fresh start %02x  %s%n", r, p, LENS[to], x, g.get(x), w.get(x), acquire.log); break; }
                    }
                if (r == 0) for (int l : new int[] {1, 0, 1, 2, 0}) { lens(p, LENS[l]); X96Clean473.UpdateData(k -> 1); if (!off) System.out.println("his XML " + acquire.log); }
            }
        }
        System.out.printf("%s: %d switches, %d of them had leftovers to take out, %d wrong; without the fix %d of %d wrong; slowest %d ms%n", bad == 0 && badOld > 0 ? "ALL OK" : "WRONG", sw / 2, moved, bad, badOld, sw / 2, worst / 1000000);
        System.exit(bad == 0 && badOld > 0 ? 0 : 1);
    }
    static int at(String s) throws Exception { Field f = Class.forName("com.RamPatcher$1").getDeclaredField(s); f.setAccessible(true); return f.getInt(null); }
}
