import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.os.SystemClock;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.ViewTreeObserver;
import android.widget.FrameLayout;

/** X96_533, what is seen of the sliders. One view draws itself, twice: the round button at the bottom of the viewfinder, across from the lens buttons, and the card under the shutter button with the seven values, Reset, and one slider for the one that is chosen.
 *  The card covers the modes and the round buttons below (black behind it), never the picture or the shutter. Another tap on the button, or "back", closes it.
 *  Android walks through its views by number when a screen goes: whoever takes one out meanwhile brings the app down (533, with the card open while the lens changed). So the card is only ever taken out by run(), after everything else. */
public final class X96Panel533 extends View implements ViewTreeObserver.OnPreDrawListener, Runnable {
    static final int BLUE = 0xffbbc5e9, INK = 0xff22262f, GREY = 0xffa9a9ad, CARD = 0xff1b1b1d, HIGH = 130;                     // the blue of the lens buttons; HIGH: of the card, in dp
    private static final int[] CELL = {5, 6, 4, -1, 1, 0, 2, 3};                                                                    // two rows of four, in Ray's order; -1: Reset
    private static X96Panel533 knob, card; private static View waits; private static int pick = 5; private static long again;                 // waits: the lens buttons a button is on its way to; again: when the card went with its screen
    private final View aux, shut; private final boolean big; private final float d; private final Paint p = new Paint(1); private final RectF q = new RectF(); private final int[] at = new int[2];
    private float x0, x1, top, hide; private int hold; private long tap; private float tapX; private X96Back533 back; private ViewTreeObserver tree;

    private X96Panel533(Context c, View aux, View shut) { super(c); this.aux = aux; this.shut = shut; big = aux == null; d = c.getResources().getDisplayMetrics().density; setContentDescription("Picture sliders"); if (!big) setClickable(true); }

    // ---- coming and going

    /** AuxButtonsLayout.onLayout: the lens buttons got their place. The button belongs beside them, in the same frame; GCam makes the screen anew when the lens changes */
    public static void at(View a) {
        try {
            if (a == null || a == waits || there(a) || !a.isShown() || !(a.getParent() instanceof FrameLayout) || X96Look533.gone()) return;
            if (a.post(new X96Panel533(a.getContext(), a, null))) waits = a;
        } catch (Throwable t) { X96Look533.say("button: " + t); }
    }
    /** the button is seen, on the same screen as these lens buttons (while a lens changes, the old screen can still be there) */
    private static boolean there(View a) { if (knob == null || !knob.isAttachedToWindow() || knob.getRootView() != a.getRootView()) return false; ViewParent f = knob.getParent(); return f instanceof View && ((View) f).isShown(); }
    @Override public void run() {
        try {
            if (big) { if (getParent() instanceof ViewGroup) ((ViewGroup) getParent()).removeView(this); return; }                         // the card, closed a moment ago
            if (waits == aux) waits = null;
            if (!aux.isAttachedToWindow() || there(aux) || !(aux.getParent() instanceof FrameLayout)) return;
            if (knob != null && knob.getParent() instanceof ViewGroup) ((ViewGroup) knob.getParent()).removeView(knob);
            boolean left = aux.getLayoutParams() instanceof FrameLayout.LayoutParams && (((FrameLayout.LayoutParams) aux.getLayoutParams()).gravity & 7) == 3;     // the lens buttons are on the left: the button goes to the right
            FrameLayout.LayoutParams l = new FrameLayout.LayoutParams(px(48), px(48), (left ? 5 : 3) | 80); l.leftMargin = l.rightMargin = px(28); l.bottomMargin = px(57);
            knob = this; ((FrameLayout) aux.getParent()).addView(this, l); X96Look533.say("button is there; sliders: " + X96Look533.text(X96Look533.get()));
            boolean soon = again != 0 && SystemClock.elapsedRealtime() - again < 5000; again = 0; if (soon && card == null && X96Lut492.photo()) open();      // another lens: the card was open, it is again
        } catch (Throwable t) { X96Look533.say("button: " + t); }
    }
    private int px(float dp) { return (int) (dp * d + .5f); }

    private void open() {
        View r = getRootView(), f = r.findViewById(0x1020002); if (!(f instanceof FrameLayout)) { X96Look533.say("no place for the sliders"); return; }      // android.R.id.content
        int id = getResources().getIdentifier("shutter_button", "id", getContext().getPackageName()); View s = id != 0 ? r.findViewById(id) : null;
        card = new X96Panel533(getContext(), null, s); ((FrameLayout) f).addView(card, new FrameLayout.LayoutParams(-1, -1)); invalidate();
    }
    /** the card goes, as soon as Android is through with what it is doing */
    static void close() { X96Panel533 c = card; card = null; if (c != null) c.post(c); if (knob != null) knob.invalidate(); }

    @Override public boolean performClick() { super.performClick(); if (big) return true; try { if (card != null) close(); else open(); } catch (Throwable t) { X96Look533.say("sliders: " + t); } return true; }
    @Override protected void onAttachedToWindow() {
        super.onAttachedToWindow(); tree = getViewTreeObserver(); tree.addOnPreDrawListener(this); if (big) try { back = X96Back533.on(this); } catch (Throwable t) { X96Look533.say("back: " + t); }
    }
    @Override protected void onDetachedFromWindow() {
        super.onDetachedFromWindow(); ViewTreeObserver o = tree != null && tree.isAlive() ? tree : getViewTreeObserver(); o.removeOnPreDrawListener(this); if (back != null) back.off(); back = null; if (card != null && (big ? card : knob) == this) { again = SystemClock.elapsedRealtime(); close(); }
    }

    /** before the screen is drawn: no button where the sliders do nothing (video), the card stays under the shutter button */
    @Override public boolean onPreDraw() {
        try {
            if (big) { if (place()) invalidate(); return true; }
            boolean ok = X96Lut492.photo(); int v = ok ? 0 : 4; if (getVisibility() != v) setVisibility(v); if (card != null && knob == this && (!ok || !isShown())) close();
        } catch (Throwable t) { X96Look533.say("place: " + t); }
        return true;
    }
    /** -> it moved */
    private boolean place() {
        int w = getWidth(), h = getHeight(); if (w == 0 || h == 0) return false; getLocationInWindow(at); int y = at[1], low = getRootWindowInsets() == null ? 0 : getRootWindowInsets().getSystemWindowInsetBottom();
        float end = h - Math.max(low, px(12)), t = end - px(HIGH), s = t - px(8), a = px(8), b = w - px(8);
        if (w > h) { a = Math.max(a, (w - px(420)) / 2f); b = w - a; s = h; } else if (shut != null && shut.isAttachedToWindow()) { shut.getLocationInWindow(at); float u = at[1] - y + shut.getHeight() + px(4); if (u > h / 2f && u <= t) { s = u; t = u + (t - u) * .5f; } }
        if (t == top && a == x0 && b == x1 && s == hide) return false; top = t; x0 = a; x1 = b; hide = s; return true;
    }

    // ---- touch

    @Override public boolean onTouchEvent(MotionEvent e) {
        if (!big) return super.onTouchEvent(e);
        float x = e.getX(), y = e.getY(); int k = e.getActionMasked();
        if (k == 0) {
            if (y >= hide && (y < top || x < x0 || x > x1)) { hold = 0; return true; } if (y < top || x < x0 || x > x1) return false;      // black around the card: nothing; the picture and the shutter: GCam's
            if (y < top + 88 * d) { int i = cell(x, y); if (CELL[i] >= 0) pick = CELL[i]; hold = CELL[i] >= 0 ? 3 : 1; invalidate(); return true; }
            hold = 2; long t = SystemClock.elapsedRealtime(); if (t - tap < 300 && Math.abs(x - tapX) < 24 * d) { tap = 0; hold = 4; put(0); } else { tap = t; tapX = x; slide(x); }
        } else if (k == 2) { if (hold == 2) { if (Math.abs(x - tapX) > 12 * d) tap = 0; slide(x); } }
        else if (k == 1 || k == 3) {
            if (hold == 1 && k == 1 && y >= top && y < top + 88 * d && CELL[cell(x, y)] < 0) { boolean any = false; for (int i = 0; i < X96Look533.N; i++) any |= X96Look533.set(i, 0); if (any) { tick(); redraw(); X96Look533.keep(); } }
            else if (hold == 2 || hold == 4) X96Look533.keep();
            hold = 0; invalidate();
        }
        return true;
    }
    private int cell(float x, float y) { int i = (int) ((x - x0) * 4 / (x1 - x0)); return (i < 0 ? 0 : i > 3 ? 3 : i) + (y < top + 45 * d ? 0 : 4); }
    private float from() { return x0 + 26 * d; }
    private float to() { return x1 - 26 * d; }
    private void slide(float x) { float v = ((x - from()) / (to() - from()) * 2 - 1) * X96Look533.MOST; put(Math.abs(v) < 1 ? 0 : Math.round(v)); }
    private void put(int v) { if (X96Look533.set(pick, v)) { if (v == 0 || v == X96Look533.MOST || v == -X96Look533.MOST) tick(); redraw(); } }
    private void tick() { performHapticFeedback(4); }
    private void redraw() { invalidate(); if (knob != null) knob.invalidate(); }

    // ---- what is seen

    @Override protected void onDraw(Canvas c) { if (!big) button(c); else if (x1 > x0) card(c); }
    private void fill(int colour) { p.setStyle(Paint.Style.FILL); p.setColor(colour); }
    private void box(Canvas c, float a, float t, float b, float e, float r, int colour) { fill(colour); q.set(a, t, b, e); c.drawRoundRect(q, r, r, p); }
    private void write(Canvas c, String s, float x, float y, float size, int colour, boolean bold) { fill(colour); p.setTextAlign(Paint.Align.CENTER); p.setTypeface(bold ? Typeface.DEFAULT_BOLD : Typeface.DEFAULT); p.setTextSize(size * d); c.drawText(s, x, y, p); }

    /** a disc, half light and half dark */
    private void button(Canvas c) {
        float m = getWidth() / 2f, r = 7.5f * d; boolean open = card != null; fill(open ? BLUE : 0xc0302c27); c.drawCircle(m, m, 18 * d, p); int ink = open ? INK : 0xffffffff;
        fill(ink); q.set(m - r, m - r, m + r, m + r); c.drawArc(q, 90, 180, true, p); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(1.6f * d); c.drawCircle(m, m, r, p);
        if (X96Look533.on()) { fill(open ? INK : BLUE); c.drawCircle(m + 11.5f * d, m - 11.5f * d, 4 * d, p); }
    }
    private void card(Canvas c) {
        int[] v = X96Look533.get(); if (hide < getHeight()) { fill(0xff000000); c.drawRect(0, hide, getWidth(), getHeight(), p); } box(c, x0, top, x1, top + HIGH * d, 20 * d, getWidth() > getHeight() ? 0xd01b1b1d : CARD); float w = (x1 - x0 - 8 * d) / 4;
        for (int k = 0; k < 8; k++) {
            int i = CELL[k]; float a = x0 + 4 * d + (k & 3) * w, m = a + w / 2, t = top + (k < 4 ? 4 : 46) * d;
            if (i < 0) { box(c, m - 34 * d, t + 5 * d, m + 34 * d, t + 35 * d, 15 * d, hold == 1 ? 0xff4a4b50 : 0xff2b2c31); write(c, "Reset", m, t + 24.5f * d, 13, X96Look533.on() ? 0xffffffff : 0xff6c6d72, false); continue; }
            boolean me = i == pick; if (me) box(c, a + 1 * d, t, a + w - 1 * d, t + 40 * d, 14 * d, 0xff34363d);
            write(c, X96Look533.NAME[i], m, t + 16 * d, 12, me ? 0xffffffff : GREY, false); write(c, X96Look533.num(v[i]), m, t + 33.5f * d, 15, v[i] != 0 ? BLUE : me ? 0xffffffff : GREY, true);
        }
        float y = top + 109 * d, a = from(), b = to(), m = (a + b) / 2, k = m + (b - a) / 2 * v[pick] / X96Look533.MOST; box(c, a, y - 2 * d, b, y + 2 * d, 2 * d, 0xff4a4b50); box(c, m - 1 * d, y - 6 * d, m + 1 * d, y + 6 * d, 1 * d, 0xff8a8b90);
        if (v[pick] != 0) box(c, Math.min(k, m), y - 2 * d, Math.max(k, m), y + 2 * d, 2 * d, BLUE); fill(BLUE); c.drawCircle(k, y, (hold == 2 ? 12 : 9.5f) * d, p);
    }
}
