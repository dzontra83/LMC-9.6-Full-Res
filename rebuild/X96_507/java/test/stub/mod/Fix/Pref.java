package mod.Fix; /** test stub */ public class Pref { public static int mode; public static int MenuValue(String k) { if (!k.equals("quick_save")) throw new Error(k); return mode; } }
