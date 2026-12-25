#!/bin/sh
# sh run.sh RamPatcher.java(decompiled from classes4, not in this repo) libgcastartup.so settings.xml ROUNDS      JDK 17+, Linux
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); mkdir -p "$T/s/com" "$T/c"; python3 -I mk.py "$1" > "$T/s/com/RamPatcher.java"
cat > "$T/s/update_data.java" <<'J'
package mod;
interface pnu {}
public class update_data { public static void UpdateData(pnu p) throws Exception { new com.RamPatcher(1); } }
J
javac -nowarn -Xlint:none -XDignore.symbol.file -d "$T/c" $(find fake "$T/s" -name '*.java') ../src/X96Clean473.java ../src/X96Keys473.java Switch473.java
python3 -I - "$T/c/mod/update_data.class" <<'P'
import sys; b = open(sys.argv[1], 'rb').read(); a, n = b'\0\x0c(Lmod/pnu;)V', b'\0\x08(Lpnu;)V'; assert b.count(a) == 1; open(sys.argv[1], 'wb').write(b.replace(a, n))      # javac cannot name GCam's package-less class here
P
java -Xmx2g -cp "$T/c" Switch473 "$2" "$3" "$4" && r=0 || r=1; rm -rf "$T"; exit $r
