import android.os.*;
import j$.util.Optional;
import java.util.*;
public class T {
    static int resets, n; static oxv mode; static jrw u;
    static void fresh() { if (u != null) { if (u.D()) u.r(); u.ev.f(); u.p(); } acquire.off = false; Handler.pass(100000); ok(Handler.Q.isEmpty(), "everything comes to an end"); mode = new oxv(nne.PHOTO); u = new jrw(mode); acquire.off = false; }
    static void ok(boolean b, String s) { n++; if (!b) throw new RuntimeException("WRONG: " + s + "   (last line: " + acquire.last + ")"); }
    static void bar(boolean on, String s) { ok(u.ev.seen == on && u.zoom == !on && ((Optional) u.i.cM()).isPresent() == on && u.shown() == (on ? 1 : 0), s); }
    static void ev(int v, String s) { ok(u.ev.ev == v && u.ev.lock == (v != 0), s + " is " + u.ev.ev); }
    static void tap() { X96Ev504.tap(); Handler.pass(1); }
    static void pass(long ms) { Handler.pass(ms); }
    static Object press() { X96Ev504.press(); pass(60); Object p = new Object(); X96Ev504.begin(p); pass(1); return p; }
    static void end(Object p) { X96Ev504.end(p); pass(1); }

    public static void main(String[] a) {
        acquire.print = a.length > 1; Object p, q;
        fresh(); bar(false, "start"); tap(); bar(true, "bar after a tap"); pass(3400); bar(true, "still there"); pass(1200); bar(false, "off after 4 s"); ev(0, "untouched");
        pass(3000); ok(Handler.Q.isEmpty(), "nothing runs when the bar is off");
        fresh(); tap(); pass(3000); tap(); pass(3000); bar(true, "new tap, 4 s again"); pass(1600); bar(false, "then off");
        fresh(); tap(); u.ev.move(-5); pass(60000); bar(true, "with a value it stays"); ev(-5, "the value too"); p = press(); pass(1400); ev(-5, "nothing changes while the photo is taken"); bar(true, "bar while it is taken"); end(p); ev(0, "0 after the photo"); bar(false, "bar off after the photo"); pass(70000); bar(false, "stays off");
        fresh(); tap(); p = press(); pass(900); end(p); bar(false, "untouched bar goes with the photo"); ev(0, "0");
        fresh(); p = press(); end(p); bar(false, "photo without a tap"); ok(resets == resets, "");
        fresh(); tap(); u.ev.move(4); pass(700); p = press(); pass(300); u.ev.move(7); pass(600); end(p); ev(7, "changed after the press: for the next photo"); bar(true, "and the bar stays"); q = press(); pass(900); end(q); ev(0, "0 after that one"); bar(false, "off");
        fresh(); tap(); u.ev.move(4); pass(700); p = press(); pass(300); tap(); pass(600); end(p); ev(0, "tap after the press: 0"); bar(true, "bar stays for the new tap"); pass(4700); bar(false, "4 s more");
        fresh(); p = new Object(); tap(); X96Ev504.begin(p); pass(10); u.ev.move(4); pass(700); q = press(); end(p); ev(4, "end of an older photo does not count"); pass(500); end(q); ev(0, "own end does");
        fresh(); tap(); u.ev.move(4); pass(600); X96Ev504.press(); pass(2900); ev(4, "photo without HDR+: waits 3 s"); pass(200); ev(0, "then 0"); bar(false, "off");
        fresh(); tap(); u.ev.move(4); pass(600); p = press(); pass(58000); ev(4, "long photo"); pass(3000); ev(0, "no end seen: 0 after a minute");
        fresh(); tap(); u.ev.move(4); pass(600); p = press(); pass(1000); q = press(); end(p); ev(4, "photo after photo: first end"); pass(800); end(q); ev(0, "last end"); 
        fresh(); u.z(); u.c(jsc.EXPOSURE, true); u.ev.move(-6); u.r(); bar(false, "panel closed"); p = press(); pass(900); end(p); ev(-6, "a value of the panel stays"); tap(); bar(true, "tap shows it"); ev(-6, "with its value"); pass(5000); bar(true, "stays"); p = press(); pass(900); end(p); ev(-6, "not changed on our bar: stays"); u.ev.move(-3); pass(600); p = press(); pass(900); end(p); ev(0, "changed on our bar: 0"); bar(false, "off");
        fresh(); tap(); u.ev.move(4); pass(600); u.z(); ok(!u.ev.seen && u.zoom && u.D(), "panel opens: bar off"); u.c(jsc.EXPOSURE, true); ok(u.ev.seen && !u.zoom && u.ev.ev == 4, "the panel shows the same value"); p = press(); pass(900); end(p); ev(0, "value of the tap: 0 after the photo"); ok(u.ev.seen && u.D(), "the panel keeps its bar"); u.r(); bar(false, "closed");
        fresh(); u.z(); u.c(jsc.EXPOSURE, true); u.r(); tap(); bar(true, "on"); u.z(); ok(u.ev.seen && !u.zoom, "panel with Exposure remembered: it is on, not switched off"); tap(); ok(u.ev.seen, "tap with the open panel changes nothing"); pass(9000); ok(u.ev.seen, "nor does time"); u.r(); bar(false, "closed");
        fresh(); u.z(); u.c(jsc.FOCUS, true); u.r(); tap(); u.z(); ok(((jsg) u.focus).seen && !u.ev.seen && u.shown() == 1, "panel with Focus remembered: only Focus"); u.r();
        fresh(); tap(); u.ev.move(4); pass(100); u.p(); bar(false, "zoom takes the bar off"); pass(5000); ev(4, "the value stays"); p = press(); pass(900); end(p); ev(0, "0 after the photo");
        fresh(); tap(); u.ev.move(4); pass(600); u.ev.f(); pass(3000); bar(true, "his reset button"); pass(2000); bar(false, "off 4 s later");
        fresh(); tap(); u.ev.move(4); pass(600); mode.a(nne.PORTRAIT); u.ev.f(); pass(600); bar(false, "other mode: off");
        fresh(); mode.a(nne.VIDEO); tap(); u.ev.move(4); pass(3000); bar(true, "video"); pass(1700); bar(false, "off 4 s after the last change"); ev(4, "value stays while filming"); tap(); bar(true, "tap brings it back"); ev(4, "with its value");
        fresh(); mode.a(nne.IMAX); tap(); ok(!u.ev.seen, "mode without controls");
        fresh(); jry s = (jry) u.state.cM(); s.d = Optional.of(1); s.e = Optional.of(1); tap(); bar(false, "shutter and ISO by hand"); s.e = Optional.empty(); tap(); bar(true, "only one of them");
        fresh(); acquire.off = true; tap(); pass(100); bar(false, "off file"); p = press(); end(p);
        fresh(); u.c(jsc.NIGHT_SIGHT, false); tap(); ok(u.night.seen && !u.ev.seen, "GCam shows another control: left alone");
        fresh(); u.n.e.d.remove(jsb.SINGLE_EXPOSURE); u.n.e.d.add(jsb.DUAL_EXPOSURE); tap(); ok(u.br.seen && !u.ev.seen && !u.zoom, "Brightness where GCam has two"); u.br.move(.7f); pass(9000); ok(u.br.seen, "stays"); p = press(); pass(900); end(p); ok(!u.br.seen && u.zoom && !((jry) u.state.cM()).b.isPresent(), "reset after the photo");
        fresh(); tap(); u.ev.move(4); pass(600); p = press(); jrw old = u; u = new jrw(mode); end(p); pass(70000); ok(old.ev.ev == 4 && u.ev.ev == 0, "camera screen made anew: nothing of the old one is touched");
        ok(X96(), "one more round");

        long seed = Long.parseLong(a[0]); Random r = new Random(seed); int photos = 0, zero = 0; acquire.print = false;
        for (int k = 0; k < 20000; k++) {
            fresh(); if (r.nextInt(6) == 0) mode.a(nne.values()[1 + r.nextInt(5)]); LinkedList<Object[]> open = new LinkedList<>(); boolean user = false; // user: value set or changed since the last press
            int panel = 0; boolean fromPanel = false;
            for (int j = 0, m = 5 + r.nextInt(30); j < m; j++) {
                switch (r.nextInt(12)) {
                    case 0: case 1: case 2: tap(); break;
                    case 3: case 4: if (u.ev.seen) { int v = r.nextInt(25) - 12; if (u.D()) { fromPanel = true; } u.ev.move(v); for (Object[] o : open) o[2] = true; } break;
                    case 5: case 6: { Object x = press(); for (Object[] o : open) o[3] = true; open.add(new Object[] {x, u.ev.ev, false, false}); photos++; break; }
                    case 7: case 8: if (!open.isEmpty()) { Object[] o = open.poll(); end(o[0]); if (!(Boolean) o[2] && !(Boolean) o[3] && !fromPanel) { ok(u.ev.ev == 0, "round " + k + " step " + j + ": exposure " + u.ev.ev + " after the photo"); zero++; } } break;
                    case 9: if (u.D()) u.r(); else u.z(); break;
                    case 10: if (u.D()) u.c(r.nextBoolean() ? jsc.EXPOSURE : jsc.FOCUS, true); else if (r.nextBoolean()) u.p(); break;
                    case 11: pass(r.nextInt(6000)); break;
                }
                pass(r.nextInt(800));
                ok(u.shown() <= 1, "two bars"); ok(u.zoom == !(u.shown() == 1) || !u.C(), "round " + k + ": bar " + u.shown() + " zoom " + u.zoom); ok(u.shown() == 1 == ((Optional) u.i.cM()).isPresent(), "choice and bar");
            }
            if (u.D()) u.r(); if (!u.ev.seen || u.ev.ev == 0) { pass(5000); ok(!u.ev.seen, "bar stays without a value"); } pass(70000); ok(Handler.Q.size() <= 1, "steps left: " + Handler.Q.size());
        }
        System.out.println("seed " + seed + ": " + n + " checks right, " + photos + " photos in random order, " + zero + " of them checked for exposure 0 afterwards");
    }
    static boolean X96() { fresh(); for (int i = 0; i < 5; i++) { tap(); u.ev.move(i + 1); pass(800); Object p = press(); pass(1200); if (u.ev.ev != i + 1) return false; end(p); if (u.ev.ev != 0 || u.ev.seen || !u.zoom) return false; pass(2000); } return true; }
}
