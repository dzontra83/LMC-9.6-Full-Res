#!/system/bin/sh
set -eu
umask 077
T=/sys/kernel/tracing
L=/vendor/lib64/camera/components/com.vivo.stats.af_9.7.so
G=x96stage_$$
I=$T/instances/$G
F=/sdcard/Download/$G.txt
[ "$(id -u)" = 0 ] && [ "$(getenforce)" = Enforcing ] || { echo "Requires root and Enforcing"; exit 1; }
case "$(sha256sum "$L")" in
5cd7c490b8bc8e7c3d66350d0b30277fb90fdcb10eed1fec85c49508209ec14a*) ;;
*) echo "AF library mismatch"; exit 1;;
esac
[ ! -e "$F" ] || exit 1
events=""
mkdir "$I"
cleanup(){
 set +e
 echo 0 > "$I/tracing_on"
 if [ -e "$I/events/$G/enable" ]; then echo 0 > "$I/events/$G/enable"; fi
 rmdir "$I" || echo "Check $I"
 for e in $events; do echo "-:$G/$e" >> "$T/uprobe_events" || echo "Check $G/$e"; done
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
echo 0 > "$I/tracing_on"
echo 2048 > "$I/buffer_size_kb"
echo boot > "$I/trace_clock"
probe(){
 echo "p:$G/$1 $L:0x$2 $3" >> "$T/uprobe_events" || exit 1
 events="$1 $events"
}
probe seed 81fac 'df=+u444(%x26):s32 conf=+u456(%x26):s32 knots=+u464(%x26):s32 valid=+u476(%x26):u8'
probe aiout 81fb0 'df=+u444(%x26):s32 conf=+u456(%x26):s32 knots=+u464(%x26):s32 valid=+u476(%x26):u8'
probe depthout 81fb8 'df=+u444(%x26):s32 conf=+u456(%x26):s32 knots=+u464(%x26):s32 valid=+u476(%x26):u8'
probe prefilter 82144 'df=+u128(%x22):s32 conf=+u140(%x22):s32 knots=+u148(%x22):s32'
probe filtered 8214c 'df=+u128(%x22):s32 conf=+u140(%x22):s32 knots=+u148(%x22):s32'
probe history 821b0 'cam=%x5:u32 knots=%x6:s32 cur=%x7:s32 df=%x12:s32 target=%x11:s32 conf=%x10:s32 threshold=%x21:s32 rawdf=%x13:s32'
probe move b2768 'dir=%x5:s32 steps=%x6:u32 cur=+u2360(%x19):s32'
probe search 782a0 'st=+u189128(%x0):u32 sel=+u476964(%x0):u32'
probe result 784ec 'st=+u189128(%x19):u32 sel=+u476964(%x19):u32'
echo 1 > "$I/events/$G/enable"
echo 1 > "$I/tracing_on"
echo "READY 60 seconds $G"
sleep 60
echo 0 > "$I/tracing_on"
cat "$I/trace" > "$F"
wc -l "$F"
getenforce
