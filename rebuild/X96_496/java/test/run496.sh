#!/bin/sh
# sh run496.sh [loud]       the new X96Dark483 in the test of 486: made-up frames, real threads, a library that is not the expected one (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
cp -r ../../../X96_483/java/test/dark "$T/s"; rm "$T"/s/*483.java; cp -r ../../../X96_486/java/test/dark/. "$T/s/"
echo 'public class X96Mem489 { static int frames() { return mod.add.setZSLFrames(); } }' > "$T/s/X96Mem489.java"
javac -nowarn -Xlint:none -d "$T/c" $(find "$T/s" -name '*.java') ../src/X96Dark483.java; r=0
java -Xmx1200m -cp "$T/c" Dark486 "$@" && java -Xmx400m -cp "$T/c" Stress486 && java -Xmx400m -cp "$T/c" Refused486 || r=1; rm -rf "$T"; exit $r
