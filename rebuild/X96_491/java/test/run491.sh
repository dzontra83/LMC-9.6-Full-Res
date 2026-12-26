#!/bin/sh
# sh run491.sh       the new part, then all tests of X96_490 with the X96Move490 of this build (needs a JDK 17+)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); S=../../../X96_490/java; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
javac -nowarn -Xlint:none -d "$T/c" $(find $S/test/fake -name '*.java') $S/src/X96Sharp490.java $S/src/X96Lamp490.java ../src/*.java $S/test/Test490.java Test491.java
r=0; java -Xmx900m -cp "$T/c" Test491 || r=1; java -Xmx900m -cp "$T/c" Test490 | tail -1 || r=1; rm -rf "$T"; exit $r
