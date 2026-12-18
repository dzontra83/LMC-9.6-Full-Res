#!/system/bin/sh
# Read-only sampling. Does not touch camera, properties, tracing or SELinux.
# Run as root, optionally specify duration in seconds (default 65).
set -u
duration=${1:-65}
case "$duration" in ''|*[!0-9]*) echo "Duration must be an integer"; exit 2;; esac
[ "$duration" -ge 10 ] && [ "$duration" -le 180 ] || exit 2
[ "$(id -u)" = 0 ] || { echo "Run via su -c"; exit 1; }
[ "$(getenforce)" = Enforcing ] || { echo "SELinux must already be Enforcing"; exit 1; }
out="/sdcard/Download/x96mem407_$$.txt"
umask 022
{
  echo "X96 407 read-only memory samples; duration=$duration"
  echo "SELinux: $(getenforce)"
  echo "stage356 marker:"
  ls -l /sdcard/Download/x96_stage356_on.txt 2>&1
  echo "gentle329 marker:"
  ls -l /sdcard/Download/x96_gentle329_off.txt 2>&1
} > "$out" || exit 1
sample() {
  echo "=== $(date '+%Y-%m-%d %H:%M:%S') uptime=$(cut -d' ' -f1 /proc/uptime) ==="
  grep -E '^(MemAvailable|MemFree|SwapFree|SwapTotal|CmaFree|CmaTotal):' /proc/meminfo
  app="$(pidof org.codeaurora.snapcam 2>/dev/null || true)"
  provider="$(getprop init.svc_debug_pid.vendor.camera-provider)"
  server="$(pidof cameraserver 2>/dev/null || true)"
  echo "app=$app provider=$provider cameraserver=$server"
  for p in $app $provider $server; do
    [ -r "/proc/$p/status" ] || continue
    echo "PID $p:"
    grep -E '^(Name|VmRSS|VmHWM|RssAnon|RssFile|RssShmem|VmSwap|Threads):' "/proc/$p/status" || true
  done
}
echo "READY - open camera and test one shot, then wait until saved. $out"
i=0
while [ "$i" -lt "$duration" ]; do
  sample >> "$out" 2>&1
  sleep 2
  i=$((i+2))
done
echo "Final SELinux: $(getenforce)" >> "$out"
echo "DONE $out"
