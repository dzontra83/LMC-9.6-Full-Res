package xenius.probe;

import android.content.SharedPreferences;
import java.lang.reflect.Method;

/** vivo's own store of numbers: 40 = treat this app as vivo's camera, 33 = the same for vivo's picture layer (2: leave that layer out), 1 = what the camera service made of it. What was there before is written down and put back, also at the next start when the app was closed meanwhile */
final class Gate {
    private final SharedPreferences keep; private Object store; private Method get, set; String why = "";
    Gate(SharedPreferences keep) {
        this.keep = keep;
        try { Class<?> c = Class.forName("android.hardware.vivocamera.VivoCameraManager"); store = c.getMethod("getInstance").invoke(null); get = c.getMethod("getInfo", int.class); set = c.getMethod("setValue", int.class, int.class); } catch (Throwable t) { why = "vivo's camera manager: " + t; }
    }
    Integer get(int k) { try { return ((Number) get.invoke(store, k)).intValue(); } catch (Throwable t) { return null; } }
    void set(int k, int v) {
        Integer old = get(k); if (old == null || old == v) return;
        try { set.invoke(store, k, v); for (int i = 0; i < 20 && !Integer.valueOf(v).equals(get(k)); i++) Thread.sleep(10); } catch (Throwable t) { why = "key " + k + ": " + t; }
    }
    /** before anything changes them; the camera service writes 33 anew each time a camera opens */
    void save() { for (int k : new int[] {33, 40}) { Integer v = get(k); if (v != null && !keep.contains("key" + k)) keep.edit().putInt("key" + k, v).commit(); } }
    void restore() { for (int k : new int[] {33, 40}) if (keep.contains("key" + k)) { set(k, keep.getInt("key" + k, 0)); keep.edit().remove("key" + k).commit(); } }
    public String toString() { return "key 1 = " + get(1) + ", 33 = " + get(33) + ", 40 = " + get(40) + (why.isEmpty() ? "" : " (" + why + ")"); }
}
