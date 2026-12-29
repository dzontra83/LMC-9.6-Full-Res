#!/bin/sh
# X96View498 and X96Str498 on a simulated phone (fake/ = small working stand-ins for Android and GCam). Needs a JDK (17+).   sh run498.sh
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find fake -name '*.java') ../src/*.java Test498.java; java -cp "$T" Test498 "$T/"; rm -rf "$T"
