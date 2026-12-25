import android.content.SharedPreferences;
import android.hardware.camera2.CameraCharacteristics;
import java.io.*;
import java.util.*;
import mod.Fix.Pref;
import mod.Fix.base;
import mod.lens.LensValue;

/** X96_473: no leftovers of another lens in GCam's library after a fast lens switch.
 *
 * LMC's patcher (com.RamPatcher) writes the values of the selected lens into the loaded library and skips every setting that is empty for it. LMC itself restarts the app for a new
 * lens; since 442 the app goes on, so a value that only the 14 mm has stayed in the library for 35 and 85 mm. Here, right before the patcher runs for the new lens, every place that
 * some lens has a value for and the new lens has not gets the library's own bytes back, read from the library file this process has loaded.
 * Called by camera_fast_restart.lmc (classes7) in place of mod.update_data.UpdateData, which it calls itself. Off: x96_clean473_off.txt */
public final class X96Clean473 {
    private X96Clean473() {}

    public static void UpdateData(pnu p) throws Exception {
        try {
            if (!acquire.flag154("x96_clean473_off.txt")) {
                Object f = p.o(CameraCharacteristics.LENS_FACING);
                base.sCam = f instanceof Integer && (Integer) f == 1 ? 0 : 1;      // as UpdateData does first: part of the lens name
                acquire.lg(clean(LensValue.GetCurrentLens()));
            }
        } catch (Throwable e) { acquire.lg("X96_473 leftovers of the last lens not checked: " + e); }
        Class.forName("mod.update_data").getDeclaredMethod("UpdateData", pnu.class).invoke(null, p);
    }

    /** setting (up to and with "_key" and its number) -> lens -> value */
    static Map<String, Map<String, String>> settings(Map<String, ?> all) {
        Map<String, Map<String, String>> m = new HashMap<>();
        for (Map.Entry<String, ?> e : all.entrySet()) {
            String k = e.getKey(); int i = k == null ? -1 : k.lastIndexOf("_key"); if (i < 0 || e.getValue() == null) continue;
            i += 4; while (i < k.length() && k.charAt(i) >= '0' && k.charAt(i) <= '9') i++;
            String lens = k.substring(i); if (!lens.isEmpty() && lens.charAt(0) != '_' || lens.startsWith("_pro")) continue;                       // _pro: the same for all lenses
            Map<String, String> v = m.get(k.substring(0, i)); if (v == null) m.put(k.substring(0, i), v = new HashMap<>());
            v.put(lens, String.valueOf(e.getValue()));
        }
        return m;
    }

    /** the bytes the patcher makes of a value, null when it writes nothing (RamPatcher.hexStringToByteArray) */
    static byte[] hex(String s) {
        if (s == null) return null;
        s = s.replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", "");
        if (s.startsWith("0x") || s.startsWith("0X")) s = s.substring(2);
        int n = s.length(); if (n == 0 || (n & 1) != 0) return null;
        byte[] b = new byte[n / 2];
        for (int i = 0; i < b.length; i++) b[i] = (byte) (Math.max(0, Character.digit(s.charAt(2 * i), 16)) * 16 + Math.max(0, Character.digit(s.charAt(2 * i + 1), 16)));
        return b;
    }

    static int number(String s, int none) { try { return Integer.parseInt(s); } catch (NumberFormatException e) { return none; } }

    private static String clean(String lens) throws Exception {
        long t = System.nanoTime(); SharedPreferences sp = Pref.getSafeSharedPreferences(); if (sp == null) return "X96_473 no settings";
        Map<String, Map<String, String>> set = settings(sp.getAll()); X96Keys473 k = X96Keys473.of(set, lens);
        // the switches: written when on, nothing written when off
        k.on("lib_unlimitedpayload_key", "adr_discardframeswithlowestscore", 4, 0); k.on("lib_unlimitedpayload_key", "adr_discardframesbracketedframesharpnessthreshold", 4, 0);
        k.on("pref_jpg_quality_key", "adr_jpgquality", 4, 0); k.on("lib_ultrashort_key", "adr_ultrashort_frame_first", 4, 0); k.on("pref_resampling_method_key", "adr_resampling_method", 4, 1);
        k.on("lib_curve_key", "adr_StartTone", 17 * 8, 0); k.on("lib_gamma_key", "adr_StartGamma", 33 * 8, 0);
        k.manual();
        byte[] bento = k.bento();                                                     // LMC writes this one only at the start of the app
        StringBuilder s = new StringBuilder(); int back = 0, seen = 0; RandomAccessFile f = null; long base = 0;
        try {
            for (Map.Entry<Integer, X96Keys473.Place> e : k.places.entrySet()) {
                X96Keys473.Place p = e.getValue(); if (p.own >= p.size) continue;
                if (f == null) { String[] l = library(); base = Long.parseLong(l[0], 16); f = new RandomAccessFile(l[1], "r"); same(f, base); }
                int a = e.getKey(); byte[] own = new byte[p.size]; boolean b = bento != null && a == X96Keys473.at("adr_bento_always_on"); if (a < 0x1000 || a + (long) p.size > text(f)) continue;     // code and constants only: there the file holds what gets loaded
                f.seek(a); f.readFully(own); if (b) System.arraycopy(bento, 0, own, 0, 4); seen++;
                String now = memory(base + a, p.size), want = print(own); acquire.mem469(base + a, own);     // always written: the print-out is not unique (see print)
                if (now.equals(want)) continue;
                back++; boolean ok = want.equals(memory(base + a, p.size));
                s.append(back == 1 ? ": " : ", ").append(p.name).append(' ').append(show(now)).append(ok ? " -> " : " NOT back to ").append(show(want));
            }
        } finally { if (f != null) f.close(); }
        return "X96_473 lens '" + lens + "': " + back + " value(s) of another lens taken out of GCam's library, " + seen + " checked, " + (System.nanoTime() - t) / 1000000 + " ms" + s;
    }

    private static String[] library() throws IOException {
        try (BufferedReader r = new BufferedReader(new FileReader("/proc/self/maps"))) {
            for (String l; (l = r.readLine()) != null; )
                if (l.contains("libgcastartup.so") && l.contains(" 00000000 ")) return new String[] {l.substring(0, l.indexOf('-')), l.substring(l.indexOf('/'))};
        }
        throw new IOException("library not found");
    }

    /** the file is the library in memory: the custom libraries carry their name here */
    private static void same(RandomAccessFile f, long base) throws Exception {
        byte[] b = new byte[8]; f.seek(0x49d256); f.readFully(b); if (!print(b).equals(memory(base + 0x49d256, 8))) throw new IOException("the file is not the library in memory");
    }

    /** end of the first segment (code and constants, never changed by the loader) */
    private static long text(RandomAccessFile f) throws IOException {
        byte[] h = new byte[56]; f.seek(0x20); long at = Long.reverseBytes(f.readLong()); f.seek(0x38); int n = f.read();
        for (int i = 0; i < n; i++) {
            f.seek(at + 56 * i); int type = Integer.reverseBytes(f.readInt()), flags = Integer.reverseBytes(f.readInt()); long off = Long.reverseBytes(f.readLong()), to = Long.reverseBytes(f.readLong());
            f.readLong(); long size = Long.reverseBytes(f.readLong());
            if (type == 1 && off == 0 && to == 0 && (flags & 2) == 0) return size;
        }
        return 0;
    }

    /** RamPatcher.readRegion(address, 8) shows the 8 bytes before the address and the 8 from it on, as print() */
    private static String memory(long a, int n) throws Exception {
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < n; i += 8) {
            String s = acquire.mem469(a + i, null); int j = s.indexOf("found:"); if (j < 0 || s.length() < j + 38) throw new IOException("memory: " + s);
            b.append(s, j + 22, j + 22 + 2 * Math.min(8, n - i));
        }
        return b.toString();
    }

    /** as LMC prints bytes: below 16 with the digits the wrong way round (0D is D0, like the byte D0) */
    static String print(byte[] b) { StringBuilder s = new StringBuilder(); for (byte x : b) s.append(String.format((x & 255) < 16 ? "%X0" : "%02X", x & 255)); return s.toString(); }

    private static String show(String s) { return s.length() > 16 ? s.substring(0, 16) + ".." : s; }
}
