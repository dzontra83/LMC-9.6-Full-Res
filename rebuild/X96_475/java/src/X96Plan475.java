/** X96_475: 85 / 200 mm, normal mode: GCam's exposure plan is taken with its own light.
 *  Rule 421b (viewfinder above ISO 3200: ISO 3200 and a longer shutter for the viewfinder's light) is made for photos without a usable plan; since 469 lets plans of up to 100 ms pass, it also
 *  replaced the plan and took 1.2 to 1.8 times its light. In a scene without lamps GCam cannot make a photo darker than its frames, so it came out too bright.
 *  Called by zsl186 in place of balISO254 / balET254. Off: x96_teleplan475_off.txt */
public final class X96Plan475 {
    static volatile boolean on;            // read by balET254 / balISO254: skip 421b

    private X96Plan475() {}

    static int iso(long et, int iso, int he) { return (int) both(et, iso, he, true); }

    static long et(long et, int iso, int he) { return both(et, iso, he, false); }

    private static long both(long et, int iso, int he, boolean i) {
        java.util.Properties p = System.getProperties(); Object id = p.get("X96ID");
        if (he != 0 || !"5".equals(id) && !"9".equals(id) || acquire.flag154("x96_teleplan475_off.txt")) return i ? acquire.balISO254(et, iso, he) : acquire.balET254(et, iso, he);
        long e = et; int s = iso;
        if (s > 3200) {                    // the 50 MP stream stops at 3200: the plan's light with a longer shutter, limits of 421b
            boolean shortest = "9".equals(p.get("X96CAM")) && !acquire.flag154("x96_tc458_off.txt") || acquire.flag154("x96_tele452_off.txt");
            e = Math.max(et, Math.min(et * s / 3200, shortest ? 66666667L : 125000000L)); s = 3200;
        }
        on = true;
        try {
            if (i) return acquire.balISO254(e, s, he);
            long r = acquire.balET254(e, s, he); Object v = p.get("X96VISO");
            if (v instanceof Integer && (Integer) v > 3200) acquire.lg("X96_475 tele: GCam's plan stays: ET=" + et + " ISO=" + iso + " -> ET=" + r + " (viewfinder ISO " + v + ", off: x96_teleplan475_off.txt)");
            return r;
        } finally { on = false; }
    }
}
