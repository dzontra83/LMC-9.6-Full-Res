#!/bin/sh
# X96Lut492 on a simulated phone (fake/ = small working stand-ins for Android). Needs a JDK (17+).   sh run492.sh
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find fake -name '*.java') ../src/*.java Test492.java; java -cp "$T" Test492 ${1:-}; rm -rf "$T"
