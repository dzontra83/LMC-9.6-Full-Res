/** test stub: keeps the log, off files from a set */ public class acquire { static final java.util.List<String> log = new java.util.ArrayList<>(); static final java.util.Set<String> off = new java.util.HashSet<>();
    public static synchronized void lg(String s) { log.add(s); } public static boolean flag154(String s) { return off.contains(s); } }
