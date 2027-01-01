import android.content.Context;
import android.content.res.Resources;
import android.graphics.*;
import android.view.*;
import android.widget.FrameLayout;
import java.util.ArrayList;

/** Somebody who touches everything in any order: taps, drags, back, video, other lenses, the phone turned. Runs on the JVM and, translated, on the phone model with the classes of the APK; both must write the same. */
public class Walk534 {
    static final Context C = new Context(); static FrameLayout root, right, left; static View shutter, aux, auxL, down; static long seed; static ArrayList<String> out = new ArrayList<String>();
    static int dice(int n) { seed = seed * 6364136223846793005L + 1442695040888963407L; return (int) ((seed >>> 33) % n); }
    static FrameLayout.LayoutParams all() { return new FrameLayout.LayoutParams(-1, -1); }
    static void screen(int w, int h, float d, int sx, int sy, int frame, boolean onLeft) {
        Resources.density = d; root = new FrameLayout(C); root.root = true; root.place(0, 0, w, h); FrameLayout content = new FrameLayout(C); content.id = 0x1020002; root.addView(content, all()); View cam = new View(C); cam.click = true; content.addView(cam, all());
        for (int i = 0; i < 2; i++) { FrameLayout f = new FrameLayout(C); content.addView(f, new FrameLayout.LayoutParams(-1, frame)); View a = new View(C); FrameLayout.LayoutParams g = all(); g.gravity = i == 0 ? 0x53 : 0x55; f.addView(a, g); if (i == 0) { left = f; auxL = a; } else { right = f; aux = a; } }
        (onLeft ? right : left).vis = 8; int s = (int) (80 * d + .5f); shutter = new View(C); shutter.id = 77; shutter.click = true; FrameLayout.LayoutParams l = new FrameLayout.LayoutParams(s, s); l.leftMargin = sx - s / 2; l.topMargin = sy - s / 2; content.addView(shutter, l); down = null;
        X96Panel533.at(auxL); X96Panel533.at(aux);
    }
    /** the screen before the new one: thrown away, sometimes its window goes first, sometimes it is forgotten, sometimes much later */
    static void old() { int k = dice(4); if (k == 1) root.windowGone(); if (k != 2) root.thrown(); if (k == 3) android.os.SystemClock.now += 30000; }
    static void frame() { Runnable r; while ((r = View.posted.poll()) != null) r.run(); ArrayList<ViewTreeObserver.OnPreDrawListener> l = new ArrayList<ViewTreeObserver.OnPreDrawListener>(View.seen.l); for (int i = 0; i < l.size(); i++) l.get(i).onPreDraw(); }
    static void touch(int k, float x, float y) { if (k == 0) down = root.hit(new MotionEvent(0, x, y)); else if (down != null) { int[] a = new int[2]; down.getLocationInWindow(a); down.onTouchEvent(new MotionEvent(k, x - a[0], y - a[1])); } out.add(k + (down == null ? " nobody" : down == shutter ? " shutter" : down instanceof X96Panel533 ? " panel" : " GCam")); }
    static void note() { Canvas c = new Canvas(); root.draw(c, 0, 0); for (int i = 0; i < c.log.size(); i++) out.add(c.log.get(i)); int[] v = X96Look533.get(); String s = "values"; for (int i = 0; i < 7; i++) s += " " + v[i]; out.add(s + " " + View.buzz + " " + View.seen.l.size() + " " + View.Back.l.size()); }
    /** n steps -> everything that was drawn, touched and said */
    static String go(int n, int first) {
        seed = first; int w = 1260, h = 2772; float d = 3.264f; boolean l = false; screen(w, h, d, 630, 2090, 2030, false); frame();
        for (int i = 0; i < n; i++) {
            int a = dice(40); float x = dice(w), y = dice(h); android.os.SystemClock.now += dice(3) == 0 ? 120 : 900;
            if (a < 7) { View f = l ? left : right; x = (l ? w - 52 * d : 52 * d) + dice(9) - 4; y = (w < h ? 2030 * h / 2772 : h) - 81 * d + dice(9) - 4; touch(0, x, y); touch(1, x, y); }                    // the button
            else if (a < 30) { y = h - 48 - (a < 11 ? 106 : a < 16 ? 64 : 21) * d + dice(20) - 10; x = dice(w); boolean two = dice(3) == 0; touch(0, x, y); if (!two) for (int j = dice(5); j > 0; j--) { x = dice(w + 400) - 200; touch(2, x, y); } touch(dice(12) == 0 ? 3 : 1, x, y); if (two) { android.os.SystemClock.now += 100; touch(0, x + dice(40) - 20, y); touch(1, x, y); } }      // the card
            else if (a < 33) { touch(0, x, y); touch(2, x + 5, y); touch(1, x, y); } else if (a == 33) { if (View.Back.l.size() > 0) View.Back.l.get(0).onBackInvoked(); } else if (a == 34) { X96Lut492.yes = false; frame(); note(); X96Lut492.yes = true; } else if (a == 35) { root.windowGone(); if (dice(2) == 0) frame(); root.windowBack(); }
            else if (a == 36) { old(); l = dice(2) == 0; w = 1260; h = 2772; screen(w, h, d, 630, 2090, 2030, l); } else if (a == 37) { old(); l = dice(2) == 0; w = 2772; h = 1260; screen(w, h, d, 2200, 630, 1260, l); } else if (a == 38) { X96Panel533.at(aux); X96Panel533.at(auxL); } else X96Look533.set(dice(7), dice(60) - 30);
            frame(); note();
        }
        for (int i = 0; i < acquire.said.size(); i++) out.add(acquire.said.get(i)); StringBuilder b = new StringBuilder(); for (int i = 0; i < out.size(); i++) b.append(out.get(i)).append('\n'); out.clear(); acquire.said.clear(); return b.toString();
    }
    /** the colours of the still, number by number */
    static String colours() {
        StringBuilder b = new StringBuilder(); float[] c = new float[3]; seed = 7; for (int k = 0; k < 17; k++) { int[] v = new int[7]; for (int i = 0; i < 7; i++) v[i] = k < 7 ? i == k ? 20 : 0 : k < 14 ? i == k - 7 ? -20 : 0 : dice(41) - 20; float[] r = X96Look533.tone(v); for (int n = 0; n < 40; n++) { for (int i = 0; i < 3; i++) c[i] = dice(256) / 255f; X96Look533.edit(c, v, r); for (int i = 0; i < 3; i++) b.append(' ').append((int) (c[i] * 65535 + .5f)); } } return b.toString();
    }
    public static void main(String[] a) { System.out.print(go(Integer.parseInt(a[0]), Integer.parseInt(a[1])) + colours()); }
}
