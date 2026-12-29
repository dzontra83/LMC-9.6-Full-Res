#!/bin/sh
# sh run027.sh [loud]       X96Uw027 with DB's numbers and made-up ones; then the whole test of 488 with the X96Wb487 of this build (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true; cp -r ../stub "$T/s"; cp -r wb/. "$T/s/"
javac -nowarn -Xlint:none -d "$T/c" $(find "$T/s" -name '*.java') ../src/*.java; r=0; java -cp "$T/c" Uw027 "$@" || r=1; sed -i 's/"3") ? "4"/"-") ? "4"/' "$T/s/X96Phone.java"; javac -nowarn -Xlint:none -cp "$T/c" -d "$T/c" "$T/s/X96Phone.java"; java -cp "$T/c" Wb488 || r=1; rm -r "$T"; exit $r
