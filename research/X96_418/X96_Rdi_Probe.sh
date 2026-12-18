#!/system/bin/sh
# Vivo V2562 X300U - read-only trace of vcf createRdiMap failures (Type A crash).
set -eu
umask 077
t=/sys/kernel/tracing
lib=/vendor/lib64/libvcf_session.so
g=x96rdi_$$
ins=$t/instances/$g
out=/sdcard/Download/$g
secs=${1:-300}
events=""
[ "$(id -u)" = 0 ] || { echo "Need su"; exit 1; }
mkdir "$out"
echo "Setting up. If setup fails see $out/errors.txt"
exec 2>"$out/errors.txt"
cleanup() {
 set +e
 if [ -d "$ins" ]; then
  echo 0 > "$ins/tracing_on"
  if [ -e "$ins/events/$g/enable" ]; then echo 0 > "$ins/events/$g/enable"; fi
  rmdir "$ins" || echo "Check trace instance $ins" >&2
 fi
 for e in $events; do echo "-:$g/$e" >> "$t/uprobe_events" || echo "Check $g/$e" >&2; done
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
info() {
 date '+%Y-%m-%d %H:%M:%S %z'; cat /proc/uptime; getenforce
 getprop ro.build.fingerprint; getprop init.svc_debug_pid.vendor.camera-provider
}
info > "$out/info.txt"
sha256sum "$lib" >> "$out/info.txt"
case "$(sha256sum "$lib")" in 10414f78418dc6200d48336bf44a53a701af34430645b755fa654894ab20be24*) ;; *) echo "vcf lib mismatch. No probes."; exit 1;; esac
[ -w "$t/uprobe_events" ] || { echo "Tracefs unavailable"; exit 1; }
mkdir "$ins"
echo 0 > "$ins/tracing_on"
echo 2048 > "$ins/buffer_size_kb"
if grep -qw boot "$ins/trace_clock"; then echo boot > "$ins/trace_clock"; fi
probe() {
 key=$1; l=$2; pc=$3; shift 3
 kind=p; [ "${1:-}" = "%return" ] && { kind=r; shift; set -- "rc=\$retval:s32"; }
 if ! echo "$kind:$g/$key $l:0x$pc $*" >> "$t/uprobe_events"; then
  echo "Cannot register $key. See $out"
  tail -n 8 "$t/error_log" >> "$out/errors.txt" || :
  exit 1
 fi
 events="$key $events"
}
# MAIN imx09e 0x49bc: after the Sony analog register (16384 - 16384/gain) is computed.
#   aG=analogRealGain sG=shortAnalogRealGain isp=ISPDigitalGain sisp=short ISP (float bits)
# vcf ScBufferManager::createRdiMap (0x1e4838). buildOLInfo aborts (Type A) when it returns
# anything other than 0 or 1. Each e_* probe sits at the start of one failure branch.
probe rdi_ret "$lib" 1e4838 '%return'
probe e_nonode "$lib" 1e520c 'x19=%x19:x64'
probe e_pastnext "$lib" 1e54cc 'rc=%x0:s32 cnt=%x28:u32 w23=%x23:u32'
probe e_past "$lib" 1e5608 'rc=%x0:s32 cnt=%x28:u32 w23=%x23:u32'
probe e_unk "$lib" 1e6bc0 'w20=%x20:s32 w28=%x28:u32'
probe e_ovf "$lib" 1e6d90 'w20=%x20:s32 w28=%x28:u32'
echo 1 > "$ins/events/$g/enable"
echo 1 > "$ins/tracing_on"
echo "READY ($secs s). Use stock camera (shoot), close it, then open Xenius and shoot until it crashes."
sleep "$secs"
echo 0 > "$ins/tracing_on"
cat "$ins/trace" > "$out/rdi.txt"
ls -t /data/tombstones/tombstone_* | grep -v pb | head -1 | xargs grep -m1 "Abort message" >> "$out/info.txt" 2>/dev/null || :
info >> "$out/info.txt"
cleanup
trap - EXIT INT TERM HUP
set -e
for e in rdi_ret e_nonode e_pastnext e_past e_unk e_ovf; do echo "$e events: $(grep -c " $e:" "$out/rdi.txt" || :)"; done
tar -czf "$out.tar.gz" -C "$out" .
echo "DONE $out.tar.gz"
