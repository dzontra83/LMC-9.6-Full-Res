#!/bin/sh
# X96Lut492 and X96View023 on a simulated phone (fake/ = small working stand-ins for Android). Needs a JDK (17+).   sh run023.sh
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find fake -name '*.java') ../src/*.java Live492.java Test023.java; echo "== LUT as in 492"; java -cp "$T" Live492; echo "== 3x and 10x"; java -cp "$T" Test023; rm -rf "$T"
