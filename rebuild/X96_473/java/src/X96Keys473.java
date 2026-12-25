import com.RamPatcher;
import java.lang.reflect.Field;
import java.util.*;

/** The places of LMC's patcher that can hold a value of some lens. Its list of about 450 settings is not copied: PatchOneSuffix runs on this subclass and Patch only takes notes.
 *  Made without its constructor (that one patches). */
final class X96Keys473 extends RamPatcher {
    static final class Place { int size, own; String name; }              // longest value any lens has; bytes the new lens writes itself

    Map<Integer, Place> places; Map<String, Map<String, String>> set; String lens;

    private X96Keys473() throws Exception { super(1); }

    static X96Keys473 of(Map<String, Map<String, String>> set, String lens) throws Exception {
        Class<?> u = Class.forName("sun.misc.Unsafe"); Field f = u.getDeclaredField("theUnsafe"); f.setAccessible(true);
        X96Keys473 k = (X96Keys473) u.getMethod("allocateInstance", Class.class).invoke(f.get(null), X96Keys473.class);
        k.places = new LinkedHashMap<>(); k.set = set; k.lens = lens; k.PatchOneSuffix(lens); return k;
    }

    @Override public void Patch(int a, String key, String none, String lens) {
        Map<String, String> v = set.get(key); if (v == null) return;
        for (Map.Entry<String, String> e : v.entrySet()) note(a, key, X96Clean473.hex(e.getValue()), e.getKey());
    }

    private void note(int a, String name, byte[] value, String of) {
        if (value == null) return;
        Place p = places.get(a); if (p == null) places.put(a, p = new Place());
        if (value.length > p.size) { p.size = value.length; p.name = name; }
        if (of.equals(lens) && value.length > p.own) p.own = value.length;
    }

    /** a switch: "size" bytes at this place when its number is not 0 (least 0) or at least "least" */
    void on(String key, String adr, int size, int least) throws Exception {
        Map<String, String> v = set.get(key); if (v == null) return;
        for (Map.Entry<String, String> e : v.entrySet()) { int n = X96Clean473.number(e.getValue(), 0); if (least == 0 ? n != 0 : n >= least) note(at(adr), key, new byte[size], e.getKey()); }
    }

    /** the free entries of the menu: address and value typed in by hand, per lens */
    void manual() {
        Map<String, String> c = set.get("pref_lib_manual_input_count_key"); int n = X96Clean473.number(c == null ? null : c.get(""), 10);
        for (int i = 1; i <= n; i++) {
            Map<String, String> a = set.get("pref_lib_input_patcher_address_key" + i), v = set.get("pref_lib_input_patcher_value_key" + i), on = set.get("pref_lib_enable_manual_patcher_session_key" + i);
            if (a == null || v == null || on == null) continue;
            for (Map.Entry<String, String> e : a.entrySet()) {
                String s = e.getValue(); if (X96Clean473.number(on.get(e.getKey()), 0) == 0) continue;
                try { note(Integer.parseInt(s.replace("0x", ""), 16), "manual " + i, X96Clean473.hex(v.get(e.getKey())), e.getKey()); } catch (NumberFormatException x) { }
            }
        }
    }

    /** "Bento always on" of the new lens; not null: the value to stand there instead of the library's own */
    byte[] bento() throws Exception {
        Map<String, String> v = set.get("bento_always_on_key"); mod.add.bento_always_on = v == null ? 0 : X96Clean473.number(v.get(lens), 0); if (v == null) return null;
        Place p = places.get(at("adr_bento_always_on")); int own = p == null ? 0 : p.own;
        for (String s : v.values()) if (X96Clean473.number(s, 0) != 0) note(at("adr_bento_always_on"), "bento_always_on_key", new byte[4], "");
        p = places.get(at("adr_bento_always_on")); if (p != null) p.own = own;
        return mod.add.bento_always_on != 0 ? X96Clean473.hex("28008052") : null;
    }

    static int at(String adr) throws Exception { Field f = Class.forName("com.RamPatcher$1").getDeclaredField(adr); f.setAccessible(true); return f.getInt(null); }
}
