#!/bin/sh
# set_progress.java -> classes6.dex. Needs JDK 17, Android SDK platform 36 and build-tools 36.0.0. Reproducible.
set -eu
cd "$(dirname "$0")"
SDK=${ANDROID_HOME:-$HOME/Android/Sdk}; AJ=$SDK/platforms/android-36/android.jar
rm -rf out; mkdir -p out/stub out/cls out/dex
javac -nowarn --release 17 -cp "$AJ" -d out/stub $(find stub -name '*.java') 2>/dev/null
javac -Xlint:-options --release 17 -cp "$AJ:out/stub" -d out/cls src/set_progress.java
"$SDK/build-tools/36.0.0/d8" --release --min-api 30 --lib "$AJ" --classpath out/stub --output out/dex $(find out/cls -name '*.class')
cp out/dex/classes.dex ../classes6.dex
sha256sum ../classes6.dex
