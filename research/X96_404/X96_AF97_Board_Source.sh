#!/system/bin/sh
# Xenius X96 403 / Vivo AF 9.7: temperature input -> compensation -> PDAF gate.
# Observes only; no property, firmware, camera settings or SELinux changes.
set -eu
umask 077
T=/sys/kernel/tracing
L=/vendor/lib64/camera/components/com.vivo.stats.af_9.7.so
G=x96board_$$
V=/vendor/lib64/camera/components/com.vivo.stats.af.interface_2.0.so
Q=/vendor/lib64/hw/camera.qcom.core.so
P=/vendor/lib64/libvcf_platform.so
I=$T/instances/$G
F=/sdcard/Download/$G.txt
[ "$(id -u)" = 0 ] && [ "$(getenforce)" = Enforcing ] || { echo "Requires root and Enforcing"; exit 1; }
case "$(sha256sum "$L")" in
5cd7c490b8bc8e7c3d66350d0b30277fb90fdcb10eed1fec85c49508209ec14a*) ;;
*) echo "AF library mismatch; no probes installed"; exit 1;;
esac
case "$(sha256sum "$V")" in
ac2d318200314c2f48be182b003e2b223ab29effec876f7f64e03da3542e5778*) ;;
*) echo "AF interface library mismatch; no probes installed"; exit 1;;
esac
case "$(sha256sum "$Q")" in
a3127611ac6f588b42c2dde4bfa74231bae415001efeb52b3117726fe282289b*) ;;
*) echo "Camera core library mismatch; no probes installed"; exit 1;;
esac
case "$(sha256sum "$P")" in
499ff495dd15d5c8aeda0f66e701f6193d360a45a3a0083741b1904b02604c97*) ;;
*) echo "VCF platform library mismatch; no probes installed"; exit 1;;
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
echo 4096 > "$I/buffer_size_kb"
echo boot > "$I/trace_clock"
probe(){
 echo "p:$G/$1 $L:0x$2 $3" >> "$T/uprobe_events" || return 1
 events="$1 $events"
}
probe_if(){
 echo "p:$G/$1 $V:0x$2 $3" >> "$T/uprobe_events" || return 1
 events="$1 $events"
}
probe_q(){
 echo "p:$G/$1 $Q:0x$2 $3" >> "$T/uprobe_events" || return 1
 events="$1 $events"
}
probe_p(){
 echo "p:$G/$1 $P:0x$2 $3" >> "$T/uprobe_events" || return 1
 events="$1 $events"
}
# Exact board-temperature utility: caller and raw integer after string parsing.
probe_p board_entry 94538 'caller=%x30:x64'
probe_p board_raw 946a0 'raw=%x0:s32'
# Filter generic tag resolution to the first eight bytes of "temperature".
probe_q tag_status 1438948 'status=%x0:s32 key8=+u0(%x20):x64 pool=%x19:u32'
echo 'key8 == 0x74617265706d6574 && pool == 134217728' > "$I/events/$G/tag_status/filter"
probe_q tag_id 1438a84 'id=%x8:x32 combined=%x10:x32 key8=+u0(%x20):x64 pool=%x19:u32'
echo 'key8 == 0x74617265706d6574 && pool == 134217728' > "$I/events/$G/tag_id/filter"
# Exact board temperature vendor-tag lookup and its two outcomes.
probe_q lookup 144517c 'node=%x0:x64 pool=%x3:u32'
probe_q lookup_result 1445180 'ptr=%x0:x64'
probe_q lookup_value 1445188 'temp=%x21:s32'
probe_q lookup_missing 14452e8 'node=%x20:x64'
probe_q af_payload 14451fc 'temp=%x21:s32 payload=%x13:x64'
# Native sensor temperature publication routes (distinct from board tag lookup).
probe_q sensor_publish 1286e6c 'sensorctx=%x21:x64 cam=+u24(%x21):u32 temp=%x0:s32'
probe_q embedded_publish 13d3050 'sensorctx=%x19:x64 temp_raw=%x17:u32'
probe_if input16 1439c 'iface=%x19:x64 inp=%x5:x64 temp=+u0(%x5):s32'
probe init_temp 44a58 'ctx=%x21:x64 new=%x16:s32'
probe set_temp 45e14 'ctx=%x19:x64 new=%x5:s32 old=+u16004(%x19):s32 tag=+u0(%x20):u32'
probe calc_input b1024 'ctx=%x0:x64 tune=%x15:x64 temp=+u16004(%x0):s32 enabled=%x8:u32 base=+u5632(%x15):s32 gap=+u5636(%x15):s32 ratio_bits=+u5640(%x15):x32'
probe temp_write 9c87c 'ctx=%x19:x64 value=%x0:s32 previous=+u100(%x23):s32 temp=+u16004(%x19):s32'
probe gate 79764 'ctx=%x19:x64 sag=%x0:s32 comp=%x2:s32'
probe limits 797f4 'ctx=%x19:x64 dfabs=%x10:s32 maxdf=%x6:s32 outside=%x7:u32 delta=%x8:s32 enabled=+u1068(%x23):u8 hi=+u1072(%x23):s32 lo=+u1076(%x23):s32 target=+u2368(%x19):s32 conf=+u140(%x21):u32'
probe reject 79840 'ctx=%x19:x64 prior=+u140(%x21):u32'
caller_status=not_requested
snapshot(){
 echo "# snapshot: $1"
 date
 echo "# provider maps, relevant libraries"
 for p in $(getprop init.svc_debug_pid.vendor.camera-provider) $(getprop init.svc_debug_pid.camera3rd-provider-1-0); do
  echo "# provider PID $p"
  cat "/proc/$p/maps" || :
 done
 echo "# primary board thermal raw reading"
 cat /sys/class/cms_class/primary_board_temp 2>&1 || :
 echo "# available configured camera thermal readings (raw, unconverted)"
 for f in /sys/cam_thermal/cam_thermal_sensor[0-4]; do
  [ -r "$f" ] || continue
  printf '# %s: ' "$f"
  cat "$f" 2>&1 || :
 done
}
{
 echo "# X96 AF 9.7 board temperature producer and tag resolution; caller_probe=$caller_status"
 sha256sum "$L" "$V" "$Q" "$P"
 snapshot before
} > "$F"
echo 1 > "$I/events/$G/enable"
echo 1 > "$I/tracing_on"
echo "READY - open camera now; 60 seconds; $F"
sleep 60
echo 0 > "$I/tracing_on"
cat "$I/trace" >> "$F"
snapshot after >> "$F"
wc -l "$F"
echo "DONE $F"
