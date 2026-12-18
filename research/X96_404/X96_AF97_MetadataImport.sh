#!/system/bin/sh
# Stock temperature publisher caller. Temporary tracefs uprobes, no metadata writes.
set -eu
umask 077
T=/sys/kernel/tracing
M=/vendor/lib64/libcamxmetadata.so
Q=/vendor/lib64/hw/camera.qcom.core.so
G=x96import_$$
I=$T/instances/$G
F=/sdcard/Download/$G.txt
[ "$(id -u)" = 0 ] && [ "$(getenforce)" = Enforcing ] || { echo "Requires root and Enforcing"; exit 1; }
case "$(sha256sum "$M")" in
4f5e98903b1c291b06eadf72e07640a597f28e051d41acfe44ee92ae3df93905*) ;;
*) echo "Metadata binary mismatch"; exit 1;;
esac
case "$(sha256sum "$Q")" in
a3127611ac6f588b42c2dde4bfa74231bae415001efeb52b3117726fe282289b*) ;;
*) echo "Camera core binary mismatch"; exit 1;;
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
 echo "SELinux: $(getenforce)"
}
trap cleanup EXIT
trap 'exit 130' INT TERM HUP
echo 0 > "$I/tracing_on"
echo 2048 > "$I/buffer_size_kb"
echo boot > "$I/trace_clock"
probe(){
 e=$1; binary=$2; offset=$3; args=$4
 echo "p:$G/$e $binary:0x$offset $args" >> "$T/uprobe_events"
 events="$e $events"
}
# Framework iterator decodes raw camera_metadata entry: w9 tag, x10 data, w11 count.
probe framework_entry "$M" 2be18 'tag=%x9:x32 ptr=%x10:x64 value=+u0(%x10):s32 count=%x11:u32 framework=+u8(%x20):x64 caller=+u8(%x29):x64'
# Native bulk import: two memcpy branches bypass previously traced numeric DoSetTag.
probe copy_inline "$M" 5ec34 'tag=%x28:x32 src=%x1:x64 dst=%x0:x64 value=+u0(%x1):s32 bytes=%x2:u64 buf=%x19:x64 caller=+u8(%x29):x64'
probe copy_region "$M" 5f1d4 'tag=%x14:x32 src=%x1:x64 dst=%x0:x64 value=+u0(%x1):s32 bytes=%x2:u64 buf=%x19:x64 caller=+u8(%x29):x64'
# Numeric native read entry, useful for differentiating source of AF lookup.
probe native_read "$M" 644b0 'tag=%x1:x32 buf=%x0:x64 cam_arg=%x3:u32 caller=%x30:x64'
for e in framework_entry copy_inline copy_region native_read; do
 echo 'tag == 0x811f003f || tag == 0x891f003f' > "$I/events/$G/$e/filter"
done
# Pointer and value observed by the exact AF lookup. Null pointer fetch may be zero.
probe af_lookup "$Q" 1445180 'ptr=%x0:x64'
probe af_value "$Q" 1445188 'temp=%x21:s32 ptr=%x0:x64'
probe af_missing "$Q" 14452e8 'node=%x20:x64'
snapshot(){
 echo "# snapshot: $1"
 date
 cat /sys/class/cms_class/primary_board_temp 2>&1 || :
 for p in $(getprop init.svc_debug_pid.vendor.camera-provider) $(getprop init.svc_debug_pid.camera3rd-provider-1-0); do
  echo "# provider PID $p"
  cat "/proc/$p/maps" || :
 done
}
{
 echo "# X96 metadata publisher; only target tag and AF read events"
 sha256sum "$M" "$Q"
 snapshot before
} > "$F"
echo 1 > "$I/events/$G/enable"
echo 1 > "$I/tracing_on"
echo "READY - open Vivo STOCK camera now; hold main 35mm preview for 25 seconds. $F"
sleep 25
echo 0 > "$I/tracing_on"
cat "$I/trace" >> "$F"
snapshot after >> "$F"
echo "DONE $F"
