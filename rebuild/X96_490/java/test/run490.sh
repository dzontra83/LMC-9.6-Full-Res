#!/bin/sh
# sh run490.sh [loud]       the three classes of X96_490 with made-up viewfinder pictures and settings (needs a JDK 17+)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
javac -nowarn -Xlint:none -d "$T/c" $(find fake -name '*.java') ../src/*.java Test490.java; r=0; java -Xmx900m -cp "$T/c" Test490 "$@" || r=1; rm -rf "$T"; exit $r
