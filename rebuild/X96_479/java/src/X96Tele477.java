/** X96_477: 85 mm in the 50 MP stream, very little light: the EV offset goes on down instead of back to 0.
 *  Up to a viewfinder light (ns x ISO) of 1e11 the offset stays as it was (-0.3 indoors, 231 / 469); from there down to -0.7 at 2e11 and flat after that. Such a frame is filled with dark
 *  things: in the hole punch photos of 25 Dec the same table and paper are 0.4 to 0.6 EV brighter on 85 mm than on 35 mm, while all photos below 1e11 are as bright as on 35 mm or darker.
 *  The EV slider moves the viewfinder by its full amount and is taken out of the light first (as in 468). Off: x96_teledark477_off.txt */
public final class X96Tele477 {
    private X96Tele477() {}

    static float ev(long light, float ev, Object slider) {
        if (light <= 0) return ev;
        double l = Math.log10(light); if (slider instanceof Float) l -= 0.30103 * (Float) slider;
        double x = Math.min(1, (l - 11) / 0.30103);
        if (x <= 0 || acquire.flag154("x96_teledark477_off.txt") || System.getProperties().get("X96MANUALNS") != null) return ev;
        return Math.min(ev, (float) (-0.3 - 0.4 * x));
    }
}
