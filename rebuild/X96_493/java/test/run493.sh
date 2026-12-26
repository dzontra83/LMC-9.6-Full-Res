#!/bin/sh
# X96Cube493 on a PC. Needs a JDK (17+).   sh run493.sh [folder for the tables, for colour493.py]
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find fake -name '*.java') ../src/*.java Test493.java; java -cp "$T" Test493 ${1:-}; rm -rf "$T"
