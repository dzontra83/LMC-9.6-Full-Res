#!/bin/sh
# Host test of set_progress against copies of the GCam classes, with a virtual clock.
set -eu
cd "$(dirname "$0")"; rm -rf out/test; mkdir -p out/test
javac -nowarn -Xlint:none -d out/test src/set_progress.java $(find test -name '*.java')
java -cp out/test T
