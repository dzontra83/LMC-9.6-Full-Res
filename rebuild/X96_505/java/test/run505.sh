#!/bin/sh
# sh run505.sh       X96Dark483 of 505: the lamp photos of 486 (made-up frames, real threads, a library that is not the expected one), then outdoors by day and the scene of all logged photos (needs a JDK)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
cp -r ../../../X96_483/java/test/dark "$T/s"; rm "$T"/s/*483.java; cp -r ../../../X96_486/java/test/dark/. "$T/s/"; cp -r dark/. "$T/s/"
sed 's/class Stress486/class StressDay505/; s/3000000000L : 270000000000L/900000000L : 162000000L/; s/66666667L/640969L/; s/b.iso = 905/b.iso = 50/; s/plan(1500, 1206, 3000, 2400)/plan(.61, .64, 6.28, 6.28)/; s/g.iso = 900/g.iso = 50/; s/g.et = 20000000L/g.et = 540000L/; s/ShotParams sp = new ShotParams();/ShotParams sp = new ShotParams(); Day505.colour(1.24, 1); P.put("X96CAM", "3");/; s/SystemClock.now = 200000; /SystemClock.now = 200000; Day505.outside(); /' "$T/s/Stress486.java" > "$T/s/StressDay505.java"
javac -nowarn -Xlint:none -d "$T/c" $(find "$T/s" -name '*.java') ../src/X96Dark483.java ../src/X96Sky505.java; r=0
for t in Dark486 Stress486 Refused486 "Day505 scenes.txt" StressDay505; do echo "-- $t"; java -Xmx1200m -cp "$T/c" $t || r=1; done; rm -rf "$T"; exit $r
