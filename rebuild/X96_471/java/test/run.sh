#!/bin/sh
# X96Hold, X96Pro471, X96Still471 (java/src) with real threads against stand-ins for Android and GCam's frame classes.   sh run.sh SESSIONS FIRST_SEED [how much faster than real time]
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d)
javac -nowarn -Xlint:none -d "$T" $(find . -name '*.java') ../src/*.java
java -Dfast="${3:-25}" -cp "$T" Threads471 "$1" "$2"; rm -rf "$T"
