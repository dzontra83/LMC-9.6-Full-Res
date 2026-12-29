#!/bin/sh
# java/src (X96Phone) and live/src (X96Lut492, X96View023) -> smali/. Needs a JDK (17+), D8 (r8.jar, or the copy inside jadx-*-all.jar) and apktool.jar 2.12.1.   sh build.sh d8.jar apktool.jar
set -eu
cd "$(dirname "$0")"; D8=$1; AT=$2; JH=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")"); T=$(mktemp -d); mkdir "$T/asm" "$T/out"; javac -cp "$AT" -d "$T/asm" ../../X96_467/Asm.java
one() {      # name, folder with src, stubs in the order they are laid over each other
    mkdir -p "$T/$1/src" "$T/$1/stub" "$T/$1/cls" "$T/$1/dex"; N=$1; S=$2; shift 2; for s in "$@"; do cp -r "$s/." "$T/$N/src"; done
    javac -nowarn -Xlint:none --release 17 -d "$T/$N/stub" $(find "$T/$N/src" -name '*.java'); javac -nowarn -Xlint:none --release 17 -cp "$T/$N/stub" -d "$T/$N/cls" "$S"/*.java
    java -Xmx1g -cp "$D8" com.android.tools.r8.D8 --release --min-api 30 --lib "$JH" --classpath "$T/$N/stub" --output "$T/$N/dex" "$T/$N"/cls/*.class; java -Xmx1g -cp "$AT:$T/asm" Asm d "$T/$N/dex/classes.dex" "$T/$N/s"; cp "$T/$N"/s/*.smali "$T/out"
}
one phone src ../../X9U_016/java/stub stub
one live ../live/src ../../X96_492/java/stub ../live/stub
rm -rf ../smali; mkdir ../smali; cp "$T"/out/*.smali ../smali/; rm -rf "$T"; ls ../smali
