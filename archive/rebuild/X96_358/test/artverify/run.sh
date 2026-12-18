#!/bin/sh
# Verify the changed classes of an unsigned APK with the connected phone's ART. Installs nothing, no camera.
# Usage: run.sh file.apk   (after java/build.sh)
set -eu
D=$(cd "$(dirname "$0")" && pwd); SDK=${ANDROID_HOME:-$HOME/Android/Sdk}; T=$(mktemp -d); P=/data/local/tmp/x96verify
OURS=$(cd "$D/../../java/out/cls" && ls *.class | sed "s/\.class$//; s/.*/'&'/" | tr '\n' ' ')
javac --release 17 -d "$T" "$D/V.java"
"$SDK/build-tools/36.0.0/d8" --min-api 30 --lib "$SDK/platforms/android-36/android.jar" --output "$T/v.jar" "$T/V.class"
adb shell "rm -rf $P && mkdir $P"; adb push -q "$T/v.jar" $P/v.jar; adb push -q "$1" $P/a.apk
adb shell "cd $P; CLASSPATH=v.jar:a.apk app_process $P V acquire X96C X96E X96F X96R X96U X96V X96K ldp ldo ktk ktl nka $OURS 2>&1; rm -rf $P"
