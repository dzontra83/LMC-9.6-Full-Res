import com.google.googlex.gcam.ShotParams;

/** the native part (native/ae485.c) as Java sees it; test/native485.py runs the real one */
public class X96Cfa187 {
    static final int[] state = new int[32]; static int answer = 1, asked; static boolean there; static final long LIB = 0x7123400000L;
    public static synchronized int d(int what, long at, int v) {
        switch (what) {
            case 0x484: asked++; if (at != LIB) throw new IllegalStateException("library at " + at); if (answer > 0) { boolean b = there; there = true; return b ? 2 : 1; } return answer;
            case 0x485: return state[(int) at];
            case 0x486: return state[(int) at] = v;
            case 0x487: Integer i = ShotParams.memory.get(at - 0x154); if (i == null) throw new IllegalStateException("SIGSEGV"); return i;
        }
        throw new IllegalStateException("d " + what);
    }
    /** GCam comes to the reference frame of a photo whose settings say v: the number it takes, -1 = chooses itself */
    static synchronized int choice(int v) { if (!there || state[24] == 0) return v; state[24] = 0; return v == 1 ? -1 : v; }
    static float f(int i) { return Float.intBitsToFloat(state[i]); }
    /** GCam measures a viewfinder frame or plans: ideal white, white, ideal room, room */
    static synchronized void plan(double... v) { if (!there) return; int n = state[5]++ & 3; for (int k = 0; k < 4; k++) state[8 + 4 * n + k] = Float.floatToRawIntBits((float) v[k]); }
    /** GCam measures the reference frame of a photo (light tet, in its ms) and finds the room at own; what it uses */
    static synchronized double reference(double tet, double own) { double low = tet / 1.1; if (!there || low < f(0) || low >= f(1)) return own; state[3] = Float.floatToRawIntBits((float) own); state[4]++; return Math.max(own, f(2)); }
}
