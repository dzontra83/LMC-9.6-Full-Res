#!/bin/sh
# X96Kind025 itself on a made-up camera (stand/)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find stand -name '*.java') ../java/src/X96Kind025.java; java -cp "$T" T; R=$?; rm -rf "$T"; exit $R
