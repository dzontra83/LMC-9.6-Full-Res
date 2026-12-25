#!/bin/sh
# sh run478.sh libgcastartup.so        needs a JDK, gcc, Mesa (EGL, GLES 3.1)
set -eu
cd "$(dirname "$0")"; LIB=$1; T=${T:-/tmp/k478/host}; J=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")/include; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
rm -rf "$T"; mkdir -p "$T/stub" "$T/cls" "$T/files"; gcc -O2 -fPIC -shared -I"$J" -I"$J/linux" -o "$T/libgl478.so" gl/gl478.c -lEGL -lGLESv2; ln -s "$(readlink -f "$LIB")" "$T/files/libgcastartup.so"
javac -nowarn -Xlint:none --release 17 -d "$T/stub" $(find ../stub -name '*.java'); javac -nowarn -Xlint:none -d "$T/cls" $(find gl -name '*.java') ../src/X96Merge478.java ../src/X96Text478.java ../src/X96Timer475.java ../src/X96Clean473.java ../src/X96Keys473.java -cp "$T/stub"
java -Dfiles="$T/files" -Dcls="$T/cls" -cp "$T/cls" States478; rm -f "$T"/files/*.txt
echo built; echo "now: cd $T; [FAULT=...] java -Djava.library.path=. -Dfiles=$T/files -cp cls Run478 W0 | fast"
