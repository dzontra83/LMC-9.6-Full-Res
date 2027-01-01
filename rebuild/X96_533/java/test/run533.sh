#!/bin/sh
# the button and the card on a desk.   sh run533.sh SCREENSHOT.jpg OUT_DIR
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); mkdir -p "$2"
javac -nowarn -Xlint:none -d "$T" $(find fake -name '*.java') ../src/*.java Test533.java
java -Djava.awt.headless=true -cp "$T" Test533 "$1" "$2"; rm -rf "$T"
