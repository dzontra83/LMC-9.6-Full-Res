#!/bin/sh
# sh run484.sh [loud]       X96Dark483 with made-up frames, then with real threads, then with a library that is not the expected one (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
cp -r ../../../X96_483/java/test/dark "$T/s"; rm "$T"/s/*483.java; cp -r dark/. "$T/s/"
javac -nowarn -Xlint:none -d "$T/c" $(find "$T/s" -name '*.java') ../src/X96Dark483.java; r=0
java -Xmx1200m -cp "$T/c" Dark484 "$@" && java -Xmx400m -cp "$T/c" Stress484 && java -Xmx400m -cp "$T/c" Refused484 || r=1; rm -rf "$T"; exit $r
