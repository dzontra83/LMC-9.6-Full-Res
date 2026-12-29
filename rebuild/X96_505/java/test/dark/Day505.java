import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.params.RggbChannelVector;
import android.os.SystemClock;
import android.util.Pair;
import java.nio.file.*;
import java.util.*;

/** X96_505: outdoors by day, with the made-up frames of Dark486; then the scene of every logged photo (light at the 35 mm, red / blue, lens, outside or not as looked at) */
public class Day505 {
    static final Map P = System.getProperties(); static final long T = 640969L; static final String OFF = "x96_sky505_off.txt";
    static void ok(boolean c, String s) { Dark486.ok(c, s); }
    static void colour(double rb, int mode) { X96Sky505.seen(new pro() { public Object a(CaptureResult.Key k) { return k == CaptureResult.CONTROL_AWB_MODE ? (Object) mode : new RggbChannelVector((float) (1.7 * rb), 1, 1, 1.7f); } public String b() { return "3"; } }); }
    static void outside() { P.put("X96CAM", "3"); acquire.vt = 162000000L; Dark486.range = 9.8; X96Tap500.tapped = false; X96Tap500.faces = 0; X96Tap500.floor = 0; acquire.off.clear(); colour(1.24, 1); }

    static void sun(String name, long et, double lamp, double size, double want) {
        for (boolean he : new boolean[] {false, true}) for (boolean own : new boolean[] {false, true}) {
            if (own && !he) continue; acquire.he = he; outside(); X96Cfa187.state[28] = 0; String n = name + (he ? ", HDR+E" : "") + (own ? ", GCam's own dark frame" : ""); Dark486.Photo p = new Dark486.Photo(et, 50, true, own).go(); int o = own ? 1 : 0;
            ok(Dark486.base == 1 && p.ours && p.b.et == et && p.b.iso == 50, n + ": not begun as one of ours " + acquire.log); int kinds = p.all >= 12 && et / 3 >= 60000 ? 2 : 1; ok(p.darks() == kinds, n + ": dark frames " + p.darks());
            if (kinds == 2) ok(p.burst.get(o).et == (long) (et / 3.0), n + ": first " + p.burst.get(o)); ok(p.burst.get(o + kinds - 1).et == (long) (et / 1.75) && p.burst.get(o + kinds - 1).iso == 50, n + ": last dark " + p.burst); for (int i = o + kinds; i < p.all; i++) ok(p.burst.get(i).et == et, n + ": regular");
            for (int i = 0; i < p.all; i++) { CaptureRequest r = p.burst.get(i); if (i < o + kinds + 2) ok(p.q.size() == Math.min(i, o), n + ": too early"); p.in(Dark486.frame(lamp, size, p.e(r), 50, 0), r); }
            ok(p.q.size() == p.all && new HashSet<>(p.q).size() == p.all && new ArrayList<>(p.q).equals(X96Hold.got), n + ": frames"); double e = p.e(p.ref()); ok(Math.abs(e * want - 1) < .02, n + ": reference 1/" + 1 / e + ", wanted 1/" + want + " " + acquire.log);
            ok(P.get("X96HL469") == null && acquire.patch == -1, n + ": the lamp switch was used"); double white = et * 50 / 5e7 * 1.002, room = white * 9.8 * 1.24;
            Pair[] v = {new Pair<>(.0005, 2.4e-6)}; mod.deeznutz.NoiseMODELer.ISO_RESULT = 50; ok(X96Dark483.noise(v) == v, n + ": noise values changed");
            if (want > 1) { ok(X96Cfa187.f(28) == 12 && Math.abs(X96Cfa187.f(2) / room / .5 - 1) < .01, n + ": limit " + X96Cfa187.f(28) + ", ground " + X96Cfa187.f(2) + " of " + room); double tet = e * et * 50 / 5e7; ok(X96Cfa187.reference(tet / 1.115, room * .7) == room * .7 && X96Cfa187.reference(tet, room * .2) == X96Cfa187.f(2), n + ": ground"); p.h.r.run(); }
            ok(X96Cfa187.f(1) == 0 && X96Cfa187.f(28) == 0, n + ": something stays for the next photo"); if (!he) System.out.printf("%-46s reference 1/%.2f of the light%n", name, 1 / e);
        }
    }
    static void none(String name, Runnable r) {
        for (boolean he : new boolean[] {false, true}) {
            acquire.he = he; outside(); r.run(); Dark486.Photo p = new Dark486.Photo(T, 50, true).go(); ok(Dark486.base == -1 && !p.ours && p.darks() == 0, name + ": burst changed " + acquire.log); for (int i = 0; i < p.all; i++) { p.in(null, p.burst.get(i)); ok(p.q.size() == i + 1, name + ": held back"); }
            ok(X96Cfa187.f(1) == 0 && acquire.patch == -1 && P.get("X96HL469") == null, name + ": not as before"); mod.Fix.Pref.merge = 3; acquire.on = true; P.remove("X96MANUALNS"); mod.what_now.GetMode = 0;
        }
        System.out.println(name + ": as before");
    }

    public static void main(String[] a) throws Exception {
        Dark486.loud = false; mod.add.zsl = 15; Dark486.heAll = 20; P.put("X96VET", 3243403L);
        sun("sun behind branches, 2.5 % burnt, 1.6 x white", T, 1.6, .025, 1.75); sun("the same, 6 x white", T, 6, .025, 1.75); sun("sun and clouds, 6 x white, 5 % burnt", T, 6, .05, 3); sun("0.5 % burnt", T, 6, .005, 1); sun("nothing burnt", T, .8, .03, 1); sun("85 mm, 1/170 s", 6000000L, 6, .025, 1.75); sun("bright day, 1/7000 s", 140000L, 6, .025, 1.75);
        none("off file", () -> acquire.off.add(OFF)); none("tapped", () -> X96Tap500.tapped = true); none("a face", () -> X96Tap500.faces = 1); none("very bright lamp, warm light", () -> colour(.6, 1)); none("white balance by hand", () -> colour(1.3, 0)); none("colour of an older viewfinder", () -> SystemClock.now += 3100);
        none("evening or a room by day", () -> acquire.vt = 1300000000L); none("another camera", () -> P.put("X96CAM", "7")); none("GR3", () -> mod.Fix.Pref.merge = 2); none("shutter by hand", () -> P.put("X96MANUALNS", 1L)); none("12 MP", () -> acquire.on = false); none("portrait", () -> mod.what_now.GetMode = 3);
        // hardly anything burnt in the viewfinder; then a lamp scene right after an outdoor photo whose end was never told
        outside(); acquire.he = false; new Dark486.Photo(T, 50, true).go(); Dark486.view(.002, 1023); acquire.log.clear(); Dark486.begin(T, 50, 50); ok(Dark486.base == -1 && Dark486.logged("photo as before"), "0.2 %: " + acquire.log);
        { outside(); Dark486.Photo p = new Dark486.Photo(T, 50, true).go().take(6, .025, i -> 0); ok(X96Cfa187.f(28) == 12, "outdoors"); acquire.vt = 270000000000L; colour(.55, 1); Dark486.range = 2; p = new Dark486.Photo(66666667L, 905, true).go(); ok(X96Cfa187.f(28) == 0 || X96Cfa187.f(1) == 0, "limit left over"); p.take(6, .003, i -> 0); ok(X96Cfa187.f(28) == 0 && Math.abs(p.e(p.ref()) * 8 - 1) < .02, "lamp after outdoors " + X96Cfa187.f(28)); p.h.r.run(); }
        for (int n : new int[] {7, 8, 11, 12}) { outside(); mod.add.zsl = n - 2; Dark486.Photo p = new Dark486.Photo(T, 50, true).go(); ok(p.darks() == (n < 8 ? 0 : n < 12 ? 1 : 2), n + " frames: " + p.darks()); p.take(6, .025, i -> 0); ok(p.q.size() == n, n + " frames lost"); } mod.add.zsl = 15;
        { outside(); Dark486.Photo p = new Dark486.Photo(100000L, 50, true).go(); ok(p.darks() == 0 && X96Cfa187.state[24] == 1, "too short a shutter " + p.burst); }
        { outside(); Dark486.Photo p = new Dark486.Photo(T, 50, true); X96Cfa187.plan(1, 2, 3, 4); p.go(); ok(p.darks() == 0 && X96Cfa187.state[24] == 1, "plan that does not fit"); }
        // one frame is lost, the clock lets the others go; the camera takes the dark frame with the wrong light
        { outside(); Dark486.Photo p = new Dark486.Photo(T, 50, true).go(); for (int i = 1; i < 4; i++) p.in(Dark486.frame(6, .025, p.e(p.burst.get(i)), 50, 0), p.burst.get(i)); ok(p.q.isEmpty(), "held"); p.h.r.run(); ok(p.q.size() == 3 && Math.abs(p.e(p.ref()) * 1.75 - 1) < .02, "lost frame"); }
        { outside(); Dark486.Photo p = new Dark486.Photo(T, 50, true).go(); for (int i = 0; i < p.all; i++) p.in(Dark486.frame(6, .025, 1, 50, 0), p.burst.get(i)); ok(p.e(p.ref()) == 1, "wrong light"); }
        // every logged photo: where was it?
        int n = 0, wrong = 0, near = 0; for (String l : Files.readAllLines(Path.of(a[0]))) { String[] w = l.split(" "); double light = Double.parseDouble(w[1]), rb = Double.parseDouble(w[2]); boolean out = w[4].equals("out"); P.put("X96CAM", w[3]); double k = w[3].equals("3") ? 1 : w[3].equals("4") ? 1.6 : 2.4; colour(rb, 1); boolean is = X96Sky505.outside((long) (light * k)); n++; if (is && !out) { wrong++; System.out.println("   " + l); } if (!is && out) { near++; System.out.println("   outside but left as before: " + l); } }
        ok(wrong == 0 && n > 100, wrong + " of " + n + " taken for outdoors"); System.out.println(n + " logged photos: none inside or under lamps taken for outdoors, " + near + " outside left as before");
        System.out.println(Dark486.bad == 0 ? "ALL OK" : Dark486.bad + " WRONG"); System.exit(Dark486.bad == 0 ? 0 : 1);
    }
}
