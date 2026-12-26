#!/bin/sh
# X96Saved495 on a PC. Needs a JDK (17+).   sh run495.sh
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find fake -name "*.java") ../src/*.java Test495.java; java -cp "$T" Test495; rm -rf "$T"
