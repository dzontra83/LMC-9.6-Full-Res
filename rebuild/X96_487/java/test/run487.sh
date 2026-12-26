#!/bin/sh
# sh run487.sh [loud]       X96Wb487 with made-up camera data (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true; cp -r ../stub "$T/s"; cp -r wb/. "$T/s/"
javac -nowarn -Xlint:none -d "$T/c" $(find "$T/s" -name '*.java') ../src/X96Wb487.java; r=0; java -cp "$T/c" Wb487 "$@" || r=1; rm -rf "$T"; exit $r
