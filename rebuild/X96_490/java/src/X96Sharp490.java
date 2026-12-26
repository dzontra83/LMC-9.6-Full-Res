import com.google.googlex.gcam.ShotParams;
import java.util.Locale;

/**
 * X96_490: blurred frames stay out of the photo. GCam lays all frames of a burst on each other, also those that were taken while the hand moved (its own filter for them has the limit 0 here).
 * The work is done in GCam's library, right before it merges (native/ae490.c): of the frames with the light of most frames, those with less than half the detail of the reference frame are let go,
 * never the reference frame itself, never more than half of them, and only when the scene shows enough detail to tell. Here: switched on for every photo of the photo mode, and what it did is written
 * to the log. Off: x96_blur490_off.txt
 * And the noise reduction for finished 50 MP photos: when it has nothing to do for the colours and its strength is so low that at most 0.2 % of the picture change (all his logged photos), it is left
 * out, 1.1 to 1.6 s less. The pink highlight fix still runs. Off: x96_clean490_off.txt
 */
public final class X96Sharp490 {
    private static volatile int hook;                   // the native part: 0 not asked yet, 1 there, -1 GCam's library is another one or may not be changed
    private static volatile int left, told;             // frames let go before this photo; photos written to the log

    private X96Sharp490() {}

    private static int state(int i) { return X96Cfa187.d(0x491, i, 0); }
    private static float part(int i) { return Float.intBitsToFloat(state(i)); }

    /** acquire.apply(ShotParams): GCam prepares a photo */
    static void shot(Object p) {
        try {
            int mode = mod.what_now.GetMode;             // 1 photo, 7 opened by another app (0: not known yet), as in X96Hold
            boolean on = p instanceof ShotParams && (mode == 0 || mode == 1 || mode == 7) && !acquire.flag154("x96_blur490_off.txt");
            if (on && hook == 0) synchronized (X96Sharp490.class) {
                if (hook == 0) {
                    long lib = acquire.base469(); if (lib == 0) { acquire.lg("X96_490 GCam's library not found yet, the next photo asks again"); return; } int r = X96Cfa187.d(0x490, lib, 0);
                    acquire.lg(r > 0 ? "X96_490 GCam leaves blurred frames out" : "X96_490 GCam's library stays as it is (" + r + "): all frames are merged, as before"); hook = r > 0 ? 1 : -1;
                }
            }
            if (hook <= 0) return;
            tell(); left = state(1); X96Cfa187.d(0x492, 0, on ? 1 : 0);
        } catch (Throwable t) { hook = -1; acquire.lg("X96_490 all frames are merged, as before: " + t); }
    }

    /** X96Hold.gone: GCam gives a frame back that it got just now. True: our own part has let it go, GCam has nothing against our frames */
    static boolean ours() { try { return hook > 0 && state(1) != left; } catch (Throwable t) { return false; } }

    /** what the native part did with the last photo; also called when the photo is finished (acquire.crg212) */
    static void tell() {
        try {
            if (hook <= 0) return; int n = state(2); if (n == told) return; told = n; int all = state(3), blurred = state(4), kept = state(5); float ref = part(6), noise = part(7);
            StringBuilder s = new StringBuilder("X96_490 "); if (!(ref > .4f * noise)) s.append("too little detail in the scene to compare ").append(all).append(" frames"); else if (blurred == 0) s.append("all ").append(all).append(" frames are sharp enough");
            else { s.append(all - kept).append(" of ").append(all).append(" frames were blurred and stay out"); if (blurred > all - kept) s.append(" (").append(blurred).append(" were, half of all have to stay)"); s.append(", detail against the reference frame:"); for (int i = 0; i < Math.min(8, all - kept); i++) s.append(String.format(Locale.US, " %.2f", part(8 + i))); }
            acquire.lg(s.append(String.format(Locale.US, "; its detail is %.1f x the noise", ref / Math.max(noise, 1e-9f))).toString());
        } catch (Throwable t) { acquire.lg("X96_490 " + t); }
    }

    /** acquire.crg212: how strongly our noise reduction works on the brightness (0 to 128 or 205); colour: the same for the colours */
    static int luma(int colour, int luma) {
        tell(); if (colour != 0 || luma <= 0 || luma > 28 || acquire.flag154("x96_clean490_off.txt")) return luma;
        acquire.lg("X96_490 clean photo: no noise reduction (" + luma + " of 128 would change next to nothing)"); return 0;
    }
}
