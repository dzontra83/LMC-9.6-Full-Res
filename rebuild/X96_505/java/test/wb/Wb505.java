import com.google.googlex.gcam.AwbInfo;
import java.nio.file.Files;
import java.util.*;
/** the 85 mm in daylight: 50 MP with the colour of DCG. Uses Wb488 (its made-up camera) */
public class Wb505 {
    static final String P2 = "_p2", MAIN = ""; static final int[] M1 = Wb488.M1, M2 = Wb488.M2;
    static AwbInfo shot(String prof, double r, double b, int[] m) { return Wb488.shot(prof, "5", r, b, m); }
    static void near(AwbInfo a, double r, double b, String w) { Wb488.ok(Math.abs(a.r / r - 1) < .0015 && Math.abs(a.b / b - 1) < .0015, w + ": " + a.r + " " + a.b + ", wanted " + r + " " + b); }
    public static void main(String[] x) throws Exception {
        android.app.Application.dir = Files.createTempDirectory("wb").toFile(); acquire.off505 = false;
        // Martin's stacked wood, 28 Dec 15:00: 50 MP, DCG 37 s later, 50 MP 19 s later. DCG came out at 1.998 / 1.637 and that is the one liked: it stays; the 50 MP photos were 1.939 / 1.671
        Wb488.wipe(); AwbInfo a = shot(MAIN, 1.939, 1.671, M1); near(a, 1.939 * .98, 1.671 * .96, "50 MP alone"); Wb488.s(37); AwbInfo d = shot(P2, 2.039, 1.706, M2); near(d, 1.998, 1.637, "DCG as it was"); Wb488.s(19); AwbInfo c = shot(MAIN, 1.956, 1.696, M2); near(c, a.r, a.b, "50 MP again");
        double red = 1.05, blue = 1.02; Wb488.ok(Math.abs(d.r / c.r / red - 1) < .002 && Math.abs(d.b / c.b / blue - 1) < .002, "the same place does not look the same"); System.out.printf("wood: 50 MP %.3f %.3f (was 1.939 1.671), DCG %.3f %.3f (as it was)%n", c.r, c.b, d.r, d.b);
        // DCG first: it keeps the camera's own colour, 50 MP follows it
        Wb488.wipe(); d = shot(P2, 2.039, 1.706, M1); Wb488.own(d, 2.039, 1.706, M1, "DCG alone"); Wb488.s(9); c = shot(MAIN, 1.945, 1.68, M2); near(c, 2.039 / 1.051, 1.706 / 1.0208, "50 MP after DCG"); Wb488.s(9); near(shot(P2, 2.03, 1.71, M2), 2.039, 1.706, "DCG again");
        // under lamps: as 488, both ways; between: in steps too small to see
        for (double[] p : new double[][] {{1.4228, 2.6298}, {1.388, 2.623}, {1.604, 2.263}}) { Wb488.wipe(); Wb488.own(shot(MAIN, p[0], p[1], M1), p[0], p[1], M1, "lamp"); Wb488.s(5); near(shot(P2, p[0] * 1.03, p[1] * .98, M2), p[0] * 1.03, p[1] * .98, "lamp, DCG"); Wb488.wipe(); Wb488.own(shot(P2, p[0], p[1], M1), p[0], p[1], M1, "lamp, DCG first"); Wb488.s(5); near(shot(MAIN, p[0], p[1], M2), p[0] / 1.03, p[1] / .98, "lamp, 50 MP second"); }
        double last = 0; for (double q = .7; q < 1.4; q += .01) { Wb488.wipe(); AwbInfo e = shot(MAIN, 1.7 * Math.sqrt(q), 1.7 / Math.sqrt(q), M1); double f = 1 - e.b / (1.7 / Math.sqrt(q)); Wb488.ok(f > -1e-6 && f < .0401 && Math.abs(f - last) < .003 && (q > .851 || f < 1e-6) && (q < 1.1 || f > .0399), "red / blue " + q + ": " + f); last = f; }
        // other lenses, off files
        for (String l : new String[] {"3", "4", "9"}) { Wb488.wipe(); Wb488.own(Wb488.shot(MAIN, l, 1.94, 1.67, M1), 1.94, 1.67, M1, "lens " + l); }
        acquire.off488 = true; Wb488.wipe(); Wb488.own(shot(MAIN, 1.94, 1.67, M1), 1.94, 1.67, M1, "off 488"); acquire.off488 = false; acquire.off = true; Wb488.own(shot(MAIN, 1.94, 1.67, M1), 1.94, 1.67, M1, "off 487"); acquire.off = false; acquire.off505 = true; Wb488.wipe(); Wb488.own(shot(MAIN, 1.94, 1.67, M1), 1.94, 1.67, M1, "off 505"); Wb488.s(5); near(shot(P2, 2.039, 1.706, M2), 1.94 * 1.03, 1.67 * .98, "off 505, DCG as in 488");
        System.out.println(Wb488.bad == 0 ? "ALL OK, " + Wb488.n + " checks" : Wb488.bad + " WRONG"); System.exit(Wb488.bad == 0 ? 0 : 1);
    }
}
