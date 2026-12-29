#!/bin/sh
# java/src -> smali/. Needs a JDK (17+), D8 (r8.jar, or the copy inside jadx-*-all.jar) and apktool.jar 2.12.1.   sh build.sh d8.jar apktool.jar
set -eu
cd "$(dirname "$0")"; D8=$1; AT=$2; JH=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")"); T=$(mktemp -d)
cp -r ../../X96_483/java/stub "$T/src"; cp -r ../../X96_500/java/stub/. "$T/src/"; cp -r ../../X96_488/java/stub/. "$T/src/"; cp -r stub/. "$T/src/"; mkdir "$T/stub" "$T/cls" "$T/dex" "$T/asm"
javac -nowarn -Xlint:none --release 17 -d "$T/stub" $(find "$T/src" -name '*.java')
javac -nowarn -Xlint:none --release 17 -cp "$T/stub" -d "$T/cls" src/*.java
java -Xmx1g -cp "$D8" com.android.tools.r8.D8 --release --min-api 30 --lib "$JH" --classpath "$T/stub" --output "$T/dex" "$T"/cls/*.class
javac -cp "$AT" -d "$T/asm" ../../X96_467/Asm.java
java -Xmx1g -cp "$AT:$T/asm" Asm d "$T/dex/classes.dex" "$T/s"
rm -rf ../smali; mkdir ../smali; cp "$T"/s/*.smali ../smali/; rm -rf "$T"; ls ../smali
