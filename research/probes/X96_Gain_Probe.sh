#!/system/bin/sh
# Vivo V2562 X300U - read-only sensor gain trace (main IMX09E vs tele S5KHPE).
# Uprobes in the vendor sensor libraries at the points where they compute the
# real analog / digital / ISP gain. Reads memory only; float values are captured
# as raw 32-bit hex and decoded offline. No remount, no setenforce, no vendor writes.
set -eu
umask 077
t=/sys/kernel/tracing
main=/vendor/lib64/camera/com.qti.sensor.imx09e.so
tele=/vendor/lib64/camera/com.qti.sensor.s5khpe.so
g=x96gain_$$
ins=$t/instances/$g
out=/sdcard/Download/$g
secs=${1:-90}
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
sha256sum "$main" "$tele" >> "$out/info.txt"
case "$(sha256sum "$main")" in e794d89065795d547262ba3db38d26f25fb7a7d40cd5f6f50beaa963fd31675c*) ;; *) echo "Main lib mismatch. No probes."; exit 1;; esac
case "$(sha256sum "$tele")" in 4556c3b11032263dd8cccf491a35355fda98404bc755218419cc4a879b179688*) ;; *) echo "Tele lib mismatch. No probes."; exit 1;; esac
[ -w "$t/uprobe_events" ] || { echo "Tracefs unavailable"; exit 1; }
mkdir "$ins"
echo 0 > "$ins/tracing_on"
echo 2048 > "$ins/buffer_size_kb"
if grep -qw boot "$ins/trace_clock"; then echo boot > "$ins/trace_clock"; fi
probe() {
 key=$1; lib=$2; pc=$3; shift 3
 if ! echo "p:$g/$key $lib:0x$pc $*" >> "$t/uprobe_events"; then
  echo "Cannot register $key. See $out"
  tail -n 8 "$t/error_log" >> "$out/errors.txt" || :
  exit 1
 fi
 events="$key $events"
}
# MAIN imx09e 0x49bc: after the Sony analog register (16384 - 16384/gain) is computed.
#   aG=analogRealGain sG=shortAnalogRealGain isp=ISPDigitalGain sisp=short ISP (float bits)
probe m_gain "$main" 49bc 'aG=+u0(%x19):x32 w4=+u4(%x19):x32 w8=+u8(%x19):x32 wc=+u12(%x19):x32 sG=+u16(%x19):x32 sreg=+u20(%x19):u32 isp=+u48(%x19):x32 sisp=+u56(%x19):x32'
# MAIN imx09e 0x574c: registers about to be written (resId, FLL, lineCount, analog/digital reg).
probe m_reg "$main" 574c 'res=+u212(%x19):u32 fll=%x26:u32 lc=%x22:u32 areg=+u8(%x19):u32 dreg=+u12(%x19):u32 sfll=+u52(%x19):u32 slc=+u28(%x19):u32 sareg=+u36(%x19):u32 sdreg=+u40(%x19):u32'
# TELE s5khpe 0x44d0: AgainReg (float + register), DgainReg, ISPGain, short variants.
probe t_gain "$tele" 44d0 'aG=+u0(%x19):x32 areg=+u4(%x19):x32 dreg=+u12(%x19):x32 sG=+u16(%x19):x32 sareg=+u20(%x19):x32 sdreg=+u28(%x19):x32 isp=+u48(%x19):x32 sisp=+u56(%x19):x32 cit=+u60(%x19):u32 scit=+u64(%x19):u32 mincit=%x21:u32'
echo 1 > "$ins/events/$g/enable"
echo 1 > "$ins/tracing_on"
echo "READY ($secs s). Same scene: 1x shot, then 3.7x shot, then 1x again. Note the times."
sleep "$secs"
echo 0 > "$ins/tracing_on"
cat "$ins/trace" > "$out/gain.txt"
info >> "$out/info.txt"
cleanup
trap - EXIT INT TERM HUP
set -e
for e in m_gain m_reg t_gain; do echo "$e events: $(grep -c " $e:" "$out/gain.txt" || :)"; done
tar -czf "$out.tar.gz" -C "$out" .
echo "DONE $out.tar.gz"
