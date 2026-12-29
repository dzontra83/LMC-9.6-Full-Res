#!/bin/sh
# X96Report501 on a JVM against tools/hdrp_decode.py.   sh report501.sh PHOTO.jpg...
set -eu
H=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); mkdir "$T/c"
cat > "$T/acquire.java" <<'J'
public class acquire { static int on = 1; public static int lvl225() { return on; } public static void lg(String s) { System.out.println(s); } }
J
cat > "$T/Run.java" <<'J'
public class Run { public static void main(String[] a) throws Exception { for (String p : a) { X96Report501.say(p); String s = X96Report501.text(new java.io.File(p)); System.out.println(s == null ? "none" : s.length() + " " + java.util.HexFormat.of().formatHex(java.security.MessageDigest.getInstance("MD5").digest(s.getBytes("ISO-8859-1")))); }
  acquire.on = 0; X96Report501.say(a[0]); acquire.on = 1; X96Report501.say("/nowhere/x.jpg"); } }
J
javac -nowarn --release 17 -d "$T/c" "$T/acquire.java" "$T/Run.java" "$H/../java/src/X96Report501.java"; java -cp "$T/c" Run "$@"; rm -rf "$T"
