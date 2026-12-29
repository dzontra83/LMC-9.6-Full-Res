#!/bin/sh
# sh runwb.sh       X96Wb487 of 505: everything 488 was checked with (off file of 505), then the 85 mm in daylight (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true; cp -r ../../../X96_488/java/stub "$T/s"; cp -r ../../../X96_488/java/test/wb/. "$T/s/"; cp -r wb/. "$T/s/"
javac -nowarn -Xlint:none -d "$T/c" $(find "$T/s" -name '*.java') ../src/X96Wb487.java ../src/X96Sky505.java; r=0; for t in Wb488 Wb505; do java -cp "$T/c" $t || r=1; done; rm -rf "$T"; exit $r
