#!/bin/sh
# sh run506.sh DIR ULTRAHDR_APP [FULL]      DIR: copies of Ultra HDR photos of GCam; FULL: a small disk (tmpfs) that may be filled. Needs a JDK, Pillow, numpy, ultrahdr_app of github.com/google/libultrahdr
set -eu
D=$1; U=$2; F=${3:-}; cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
javac -nowarn -Xlint:none -d "$T" acquire.java Uhdr506.java ../src/X96Uhdr506.java; python3 test506.py "$D" "$U"; r=0; java -Xmx1200m -cp "$T" Uhdr506 "$D" $F || r=1; python3 test506.py "$D" "$U" check || r=1; rm -rf "$T"; exit $r
