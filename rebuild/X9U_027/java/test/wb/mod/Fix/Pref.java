package mod.Fix; public class Pref { public static int gcam; public static int MenuValue(String s) { return s.startsWith("pref_gcam_awb_key") ? gcam : 0; } }
