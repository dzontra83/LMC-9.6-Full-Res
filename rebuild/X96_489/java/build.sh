#!/bin/sh
# java/src -> smali/X96Mem489.smali. Needs a JDK (17), D8 (r8.jar, or the copy inside jadx-*-all.jar) and apktool.jar 2.12.1.   sh build.sh d8.jar apktool.jar
set -eu
cd "$(dirname "$0")"; D8=$1; AT=$2; JH=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")"); T=$(mktemp -d); mkdir "$T/stub" "$T/cls" "$T/dex" "$T/asm"
javac -nowarn -Xlint:none --release 8 -d "$T/stub" $(find stub -name '*.java')          # 8: LMC has classes named var
javac -nowarn -Xlint:none --release 8 -cp "$T/stub" -d "$T/cls" src/*.java
java -Xmx1g -cp "$D8" com.android.tools.r8.D8 --release --min-api 30 --lib "$JH" --classpath "$T/stub" --output "$T/dex" "$T"/cls/*.class
javac -cp "$AT" -d "$T/asm" ../../X96_467/Asm.java
java -Xmx1g -cp "$AT:$T/asm" Asm d "$T/dex/classes.dex" "$T/s"
rm -rf ../smali; mkdir ../smali; for f in "$T"/s/*.smali; do sed 's/Lmod\/Fix\/base;->object:Ljava\/lang\/Object;/Lmod\/Fix\/base;->object:Lhoh;/' "$f" > ../smali/$(basename "$f"); done; rm -rf "$T"; ls ../smali      # a stub in a package can't name GCam's hoh
