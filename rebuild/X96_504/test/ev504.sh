#!/bin/sh
# X96Ev504 itself against stand-ins of GCam's controls (as read in jrw, jsl, AmbientModeSupport$AmbientController). Needs a JDK.   sh ev504.sh [seed ...]      sh ev504.sh -v seed: with its log lines
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); javac -nowarn -Xlint:none -d "$T" $(find stand -name '*.java') ../java/src/X96Ev504.java
v=; if [ "${1:-}" = -v ]; then v=v; shift; fi; for s in ${*:-1 2 3}; do java -cp "$T" T "$s" $v; done; rm -r "$T"
