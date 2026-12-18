#!/system/bin/sh
# Xenius X96 403 / Vivo AF 9.7: temperature input -> compensation -> PDAF gate.
# Observes only; no property, firmware, camera settings or SELinux changes.
set -eu
umask 077
T=/sys/kernel/tracing
L=/vendor/lib64/camera/components/com.vivo.stats.af_9.7.so
G=x96source_$$
V=/vendor/lib64/camera/components/com.vivo.stats.af.interface_2.0.so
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
# Before PAC at dispatcher entry. Caller address maps to upstream code.
probe_if interface_entry 14260 'iface=%x0:x64 list=%x1:x64 count=+u8(%x1):s32 caller=%x30:x64'
# External type 16 branch, before loading actual incoming temperature.
probe_if input16 1439c 'iface=%x19:x64 inp=%x5:x64 temp=+u0(%x5):s32'
probe init_temp 44a58 'ctx=%x21:x64 new=%x16:s32'
probe set_temp 45e14 'ctx=%x19:x64 new=%x5:s32 old=+u16004(%x19):s32 tag=+u0(%x20):u32'
probe calc_input b1024 'ctx=%x0:x64 tune=%x15:x64 temp=+u16004(%x0):s32 enabled=%x8:u32 base=+u5632(%x15):s32 gap=+u5636(%x15):s32 ratio_bits=+u5640(%x15):x32'
probe temp_write 9c87c 'ctx=%x19:x64 value=%x0:s32 previous=+u100(%x23):s32 temp=+u16004(%x19):s32'
probe gate 79764 'ctx=%x19:x64 sag=%x0:s32 comp=%x2:s32'
probe limits 797f4 'ctx=%x19:x64 dfabs=%x10:s32 maxdf=%x6:s32 outside=%x7:u32 delta=%x8:s32 enabled=+u1068(%x23):u8 hi=+u1072(%x23):s32 lo=+u1076(%x23):s32 target=+u2368(%x19):s32 conf=+u140(%x21):u32'
probe reject 79840 'ctx=%x19:x64 prior=+u140(%x21):u32'
# Optional caller probe: pre-PAC link register, filtered to temperature parameter.
# If unsupported, the direct temperature store and gate still provide the test.
caller_status=unavailable
if probe param41 45420 'ctx=%x0:x64 tag=+u0(%x1):u32 value=+u8(%x1):s32 caller=%x30:x64'; then
 if echo 'tag == 41' > "$I/events/$G/param41/filter"; then
  caller_status=enabled
 else
  echo "-:$G/param41" >> "$T/uprobe_events"
  # cleanup may remove an already-removed optional event; remove from list.
  events="${events#param41 }"
 fi
fi
snapshot(){
 echo "# snapshot: $1"
 date
 echo "# provider maps, relevant libraries"
 for p in $(getprop init.svc_debug_pid.vendor.camera-provider) $(getprop init.svc_debug_pid.camera3rd-provider-1-0); do
  echo "# provider PID $p"
  cat "/proc/$p/maps" || :
 done
 echo "# available configured camera thermal readings (raw, unconverted)"
 for f in /sys/cam_thermal/cam_thermal_sensor[0-4]; do
  [ -r "$f" ] || continue
  printf '# %s: ' "$f"
  cat "$f" 2>&1 || :
 done
}
{
 echo "# X96 AF 9.7 temperature upstream; caller_probe=$caller_status"
 sha256sum "$L" "$V"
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
