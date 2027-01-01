import android.content.Context;
import android.content.res.Resources;
import android.graphics.Canvas;
import android.view.*;
import android.widget.FrameLayout;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.*;
import java.util.*;
import javax.imageio.ImageIO;

/** the button and the card on a made-up camera screen with the sizes of his screenshot: java Test534 SCREENSHOT.jpg OUT_DIR. Draw lists go to OUT_DIR/draw.txt, for the phone model (verify534.py) */
public class Test534 {
    static final Context C = new Context(); static FrameLayout root, content, left, right; static View aux, shutter, auxL; static int bad; static PrintWriter lists; static View cam;
    static void ok(String n, boolean y, Object got) { System.out.println((y ? "ok     " : "WRONG  ") + n + (y ? "" : ": " + got)); if (!y) bad++; }
    static FrameLayout.LayoutParams all() { return new FrameLayout.LayoutParams(-1, -1); }
    /** w x h window; viewfinder over `low` px of black; the frame of the lens buttons ends 45 dp under the picture, as on his phone */
    static void screen(int w, int h, float d, int sx, int sy, int frame) {
        Resources.density = d; View.seen = new ViewTreeObserver(); root = new FrameLayout(C); root.root = true; root.place(0, 0, w, h); content = new FrameLayout(C); content.id = 0x1020002; root.addView(content, all());
        cam = new View(C) { @Override public boolean onTouchEvent(MotionEvent e) { return true; } }; content.addView(cam, all());
        for (int i = 0; i < 2; i++) { FrameLayout f = new FrameLayout(C); FrameLayout.LayoutParams l = new FrameLayout.LayoutParams(-1, frame); content.addView(f, l); View a = new View(C); FrameLayout.LayoutParams g = all(); g.gravity = i == 0 ? 0x53 : 0x55; f.addView(a, g); if (i == 0) { left = f; auxL = a; } else { right = f; aux = a; } }
        int s = Math.round(80 * d); shutter = new View(C); shutter.id = 77; shutter.click = true; FrameLayout.LayoutParams l = new FrameLayout.LayoutParams(s, s); l.leftMargin = sx - s / 2; l.topMargin = sy - s / 2; content.addView(shutter, l);
    }
    static void frame() { while (!View.posted.isEmpty()) View.posted.poll().run(); for (ViewTreeObserver.OnPreDrawListener x : new ArrayList<>(View.seen.l)) x.onPreDraw(); }
    static View knob(FrameLayout f) { for (View v : f.kids) if (v instanceof X96Panel533) return v; return null; }
    static View card() { return knob(content); }
    static String shot(String name, BufferedImage bg) throws Exception {
        Canvas c = new Canvas(); BufferedImage b = null; if (bg != null) { b = new BufferedImage(bg.getWidth(), bg.getHeight(), BufferedImage.TYPE_INT_RGB); c.g = b.createGraphics(); c.g.drawImage(bg, 0, 0, null); c.g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON); c.g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON); }
        root.draw(c, 0, 0); lists.println("== " + name); for (String s : c.log) lists.println(s); if (b != null) ImageIO.write(b, "png", new File(name + ".png")); return String.join("\n", c.log);
    }
    static View down; static void touch(int k, float x, float y) { if (k == 0) down = root.hit(new MotionEvent(0, x, y)); else if (down != null) { int[] a = new int[2]; down.getLocationInWindow(a); down.onTouchEvent(new MotionEvent(k, x - a[0], y - a[1])); } }
    static void tap(float x, float y) { touch(0, x, y); touch(1, x, y); frame(); }
    static void close() { View v = knob(right); tap(v.x + v.w / 2f, v.y + v.h / 2f); }
    static String now() { return Arrays.toString(X96Look533.get()); }

    public static void main(String[] z) throws Exception {
        BufferedImage bg = ImageIO.read(new File(z[0])); String o = z[1] + "/"; lists = new PrintWriter(o + "draw.txt"); int w = bg.getWidth(), h = bg.getHeight(); float d = w / 386f;
        screen(w, h, d, 585 * w / 1171, 1942 * h / 2576, Math.round(1553f * h / 2576 + 110 * d));
        // ---- the button
        X96Panel533.at(auxL); X96Panel533.at(aux); frame(); ok("both frames shown at first: one button only", knob(left) != null ^ knob(right) != null, null);
        left.vis = 8; X96Panel533.at(aux); frame(); View k = knob(right); ok("the lens buttons are on the right: the button is in their frame, on the left, none in the other", k != null && knob(left) == null, null);
        int[] a = new int[2]; k.getLocationInWindow(a); float mx = a[0] + k.w / 2f, my = a[1] + k.h / 2f; ok("where he circled it (35 to 330, 1545 to 1695 of 1171 x 2576), level with 1x: " + Math.round(mx * 1171 / w) + " " + Math.round(my * 2576 / h), mx * 1171 / w > 80 && mx * 1171 / w < 290 && Math.abs(my * 2576 / h - 1641) < 12, null);
        for (int i = 0; i < 5; i++) X96Panel533.at(aux); frame(); ok("more layouts: still one, one listener", right.kids.size() == 2 && View.seen.l.size() == 1, right.kids.size() + " " + View.seen.l.size());
        shot(o + "1_button", bg); X96Lut492.yes = false; frame(); ok("video: no button", !k.isShown(), null); X96Lut492.yes = true; frame(); ok("photo again: there", k.isShown(), null);
        // ---- the card
        tap(mx, my); View c = card(); ok("a tap: the card is there", c != null, null); shot(o + "2_open", bg); float vf = 1751f * h / 2576, sh = shutter.y + shutter.h;
        float top = -1, low = 0, hide = h; for (String s : shot("x", null).split("\n")) { String[] q = s.split(" "); if (q[0].equals("rect")) hide = Float.parseFloat(q[2]); if (q[0].equals("round") && top < 0) { top = Float.parseFloat(q[2]); low = Float.parseFloat(q[4]); } }
        ok(String.format(Locale.US, "under the shutter (%.0f), over the gesture line, black from %.0f, card %.0f to %.0f of %d", sh, hide, top, low, h), hide >= sh && top >= hide && low <= h - 48 && top > vf, null);
        float L = 8 * d, R = w - 8 * d, cw = (R - L) / 4, sy = top + 109 * d, from = L + 26 * d, to = R - 26 * d, r1 = top + 24 * d, r2 = top + 66 * d;
        down = null; touch(0, w / 2f, 800); ok("the picture stays GCam's (tap to focus)", down == cam, down); touch(1, 0, 0); touch(0, shutter.x + 10, shutter.y + shutter.h / 2f); ok("the shutter stays GCam's", down == shutter, down); down = null; touch(0, 3, h - 3); ok("black beside the card: nobody gets it", down == c, down); touch(1, 3, h - 3);
        touch(0, (from + to) / 2, sy); ok("exposure first; the middle is 0", now().equals("[0, 0, 0, 0, 0, 0, 0]"), now()); touch(2, from + (to - from) * .6f, sy); ok("to 60 % of the way: +2.0", now().equals("[0, 0, 0, 0, 0, 4, 0]"), now()); shot(o + "3_exposure", bg); touch(1, from + (to - from) * .6f, sy); frame(); ok("kept", android.app.Application.kept.get("Exposure") == 4, android.app.Application.kept);
        int[][] at = {{1, 0, 6, -3}, {2, 0, 4, 8}, {0, 1, 1, -2}, {1, 1, 0, 4}, {2, 1, 2, 20}, {3, 1, 3, -20}}; int[] want = {0, 0, 0, 0, 0, 4, 0};                                         // column, row, which value, how far
        for (int[] q : at) { android.os.SystemClock.now += 1000; String was = now(); tap(L + (q[0] + .5f) * cw, q[1] == 0 ? r1 : r2); ok("a tap on " + X96Look533.NAME[q[2]] + " only chooses it", now().equals(was), now()); float x = from + (to - from) * (q[3] == 20 ? 2f : q[3] == -20 ? -1f : .5f + q[3] / 40f); touch(0, from + (to - from) * .5f, sy); touch(2, x, sy); touch(1, x, sy); want[q[2]] = q[3]; ok("   and moves it: " + X96Look533.num(q[3]), now().equals(Arrays.toString(want)), now()); }
        shot(o + "4_all", bg); ok("the button shows that something is set", shot("x", null).contains("circle " + String.format(Locale.US, "%.3f", k.w / 2f + 11.5f * d)), null);
        android.os.SystemClock.now += 1000; touch(0, from + 20, sy); touch(1, from + 20, sy); android.os.SystemClock.now += 150; touch(0, from + 22, sy); touch(1, from + 22, sy); want[3] = 0; ok("two taps on the slider: 0", now().equals(Arrays.toString(want)), now());
        float rx = R - cw / 2; touch(0, rx, r1); touch(1, rx, sy); ok("a finger that slips off Reset: nothing", now().equals(Arrays.toString(want)), now()); tap(rx, r1); ok("Reset: all 0, kept", now().equals("[0, 0, 0, 0, 0, 0, 0]") && android.app.Application.kept.get("WB") == 0, now()); shot(o + "5_reset", bg);
        // ---- closing
        ok("back is asked for once", View.Back.l.size() == 1, View.Back.l.size()); View.Back.l.get(0).onBackInvoked(); frame(); ok("back closes the card only", card() == null && k.isShown() && View.Back.l.isEmpty() && View.seen.l.size() == 1, null);
        tap(mx, my); tap(mx, my); ok("button twice: open and closed", card() == null && View.Back.l.isEmpty(), null); tap(mx, my); touch(0, mx, my); touch(1, mx, my); touch(0, mx, my); touch(1, mx, my); frame(); ok("closed and opened again before Android got to it: one card", card() != null && content.kids.stream().filter(v -> v instanceof X96Panel533).count() == 1 && View.Back.l.size() == 1, content.kids); X96Lut492.yes = false; frame(); frame(); ok("video mode closes it", card() == null, null); X96Lut492.yes = true; frame();
        tap(mx, my); root.windowGone(); frame(); root.windowBack(); frame(); ok("another app in front and back (533 died here): the card is still there", card() != null && View.Back.l.size() == 1, null);
        for (int q = 0; q < 2; q++) { X96Look533.set(1, 7); FrameLayout was = root, oc = content; if (q == 0) root.windowGone(); root.thrown(); ok(q == 0 ? "another lens with the card open, the window goes and the screen is thrown away (533 died here)" : "   and once more, only thrown away", View.Back.l.isEmpty(), null); android.os.SystemClock.now += 900;
            screen(w, h, d, 585 * w / 1171, 1942 * h / 2576, Math.round(1553f * h / 2576 + 110 * d)); left.vis = 8; X96Panel533.at(aux); frame(); frame(); ok("   new screen: button and card are there again, values stay, nothing left in the old one", knob(right) != null && card() != null && oc.kids.stream().noneMatch(v -> v instanceof X96Panel533) && View.Back.l.size() == 1 && now().equals("[0, 7, 0, 0, 0, 0, 0]"), now()); }
        tap(mx, my); ok("closed", card() == null, null); root.thrown(); screen(w, h, d, 585 * w / 1171, 1942 * h / 2576, Math.round(1553f * h / 2576 + 110 * d)); left.vis = 8; X96Panel533.at(aux); frame(); ok("another lens with the card closed: it stays closed", knob(right) != null && card() == null, null);
        tap(mx, my); root.thrown(); android.os.SystemClock.now += 60000; screen(w, h, d, 585 * w / 1171, 1942 * h / 2576, Math.round(1553f * h / 2576 + 110 * d)); left.vis = 8; X96Panel533.at(aux); frame(); ok("the camera opened again a minute later: closed", knob(right) != null && card() == null, null);
        X96Panel533.at(aux); root.thrown(); View dead = aux; X96Panel533.at(dead); screen(w, h, d, 585 * w / 1171, 1942 * h / 2576, Math.round(1553f * h / 2576 + 110 * d)); left.vis = 8; X96Panel533.at(aux); frame(); ok("an old screen that still asks for a button does not keep the new one from getting it", knob(right) != null, null);
        // ---- other screens
        tap(mx, my); right.vis = 8; left.vis = 0; X96Panel533.at(auxL); frame(); frame(); k = knob(left); ok("lens buttons on the left: the button goes to the right", k != null && k.x > w / 2 && knob(right) == null, null); ok("   the card stays open", card() != null && View.Back.l.size() == 1, null);
        root.thrown(); screen(h, w, d, h - Math.round(200 * d), w / 2, w); left.vis = 8; X96Panel533.at(aux); frame(); frame(); ok("phone turned: a card of 420 dp in the middle, glass", shot("x", null).contains("#d01b1b1d"), null); shot(o + "6_turned", null); down = null; touch(0, 5, w - 5); ok("   beside it the picture is GCam's", down == cam, down);
        close(); root.thrown(); screen(1080, 2400, 2.75f, 540, 2250, 2000); left.vis = 8; X96Panel533.at(aux); frame(); k = knob(right); tap(k.x + 50, k.y + 50); ok("a phone without room under the shutter: the card lies at the bottom all the same", card() != null && shot("x", null).contains("text Tint"), null); shot(o + "7_short", null);
        // ---- what goes wrong
        content.id = 5; View.Back.d.getClass(); k = knob(right); tap(k.x + 50, k.y + 50); tap(k.x + 50, k.y + 50); ok("no place for the card: a line in the log, no more", acquire.said.get(acquire.said.size() - 1).contains("no place"), acquire.said);
        X96Panel533.at(null); X96Panel533.at(new View(C)); frame(); ok("nothing in the log about errors", acquire.said.stream().noneMatch(s -> s.contains("Exception") || s.contains("Error")), acquire.said);
        lists.close(); System.out.println(bad == 0 ? "all right" : bad + " WRONG"); System.exit(bad);
    }
}
