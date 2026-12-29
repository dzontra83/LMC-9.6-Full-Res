#!/bin/sh
# sh run029.sh IN.rgb OUT.rgb WIDTH HEIGHT      (8 bit RGB without a header; needs a JDK and clang)
set -eu
I=$(realpath "$1"); O=$(realpath -m "$2"); cd "$(dirname "$0")"; T=$(mktemp -d)
clang -O3 -ffast-math -march=native -shared -fPIC -o "$T/libx96dark029.so" ../../native/dark029.c
javac -nowarn -Xlint:none -d "$T" stub/acquire.java ../stub/android/os/SystemClock.java ../src/X96Dark029.java Run029.java 2>/dev/null
java -Xmx2g -Djava.library.path="$T" -cp "$T" Run029 "$I" "$O" "$3" "$4"
