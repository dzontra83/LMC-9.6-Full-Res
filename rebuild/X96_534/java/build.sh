#!/bin/sh
# java/src -> smali/, without D8 and apktool: javac, then tools/dex/java2smali.py.   sh build.sh
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); mkdir "$T/stub" "$T/cls"
javac -nowarn -Xlint:none --release 8 -d "$T/stub" $(find stub -name '*.java')
javac -nowarn -Xlint:none --release 8 -XDstringConcat=inline -g:none -cp "$T/stub" -d "$T/cls" src/*.java
rm -rf ../smali; python3 -B ../../../tools/dex/java2smali.py ../smali "$T"/cls/*.class; rm -rf "$T"
