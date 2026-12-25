#!/bin/sh
# sh run483.sh [loud]       X96Dark483 with made-up frames (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
javac -nowarn -Xlint:none -d "$T" $(find dark -name '*.java') ../src/X96Dark483.java; java -Xmx1200m -cp "$T" Dark483 "$@" && java -Xmx400m -cp "$T" Stress483; r=$?; rm -rf "$T"; exit $r
