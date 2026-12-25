package mod.Fix;
import java.util.*;
/** as in classes4 */
public class Pref {
    public static Map<String, String> set;
    public static android.content.SharedPreferences getSafeSharedPreferences() { return () -> new HashMap<String, Object>(set); }
    public static boolean hasKey(String k) { return set.containsKey(k); }
    public static String MenuValueString(String k) { return set.getOrDefault(k, ""); }
    public static int MenuValue(String k) { try { return Integer.parseInt(set.getOrDefault(k, "0")); } catch (NumberFormatException e) { return 0; } }
    public static int MenuValueLens(String k) { return MenuValue(mod.lens.LensValue.SetLensKeyValue(k)); }
}
