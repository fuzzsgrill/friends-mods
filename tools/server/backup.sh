#!/bin/bash
# Back up the friends server's world and config while it runs. Installed on VM 200 as ~/backup.sh and
# run by cron (see README). Usage: backup.sh [force]   (force = back up even if nobody has played)
#
# Keeps the newest 12 backups, plus the last one of each day for 14 days. Only ever deletes its own
# auto-*.tgz files; backups made by hand are left alone.
set -u
export TZ=America/Denver   # file names and log in our time; the VM itself runs on UTC
C=fuzz-mc-1; DATA=$HOME/data; OUT=$HOME/backups/auto; KEEP_NEWEST=12; KEEP_DAYS=14; MIN_FREE_GB=15
mkdir -p "$OUT"
exec 9>"$OUT/.lock"; flock -n 9 || { echo "$(date '+%F %T') another backup is running"; exit 0; }
say() { echo "$(date '+%F %T') $*"; }
rcon() { timeout 60 docker exec "$C" rcon-cli "$1" </dev/null 2>&1; }

last=$(ls -1 "$OUT"/auto-*.tgz 2>/dev/null | sort | tail -1)
if [ "${1:-}" != force ] && [ -n "$last" ] && [ -z "$(find "$DATA/world/playerdata" -name '*.dat' -newer "$last" -print -quit)" ]; then
  say "skipped: nobody has played since $(basename "$last")"; exit 0
fi
free=$(df -BG --output=avail "$OUT" | tail -1 | tr -dc 0-9)
[ "$free" -ge "$MIN_FREE_GB" ] || { say "FAILED: only ${free} GB free"; exit 1; }

new="$OUT/auto-$(date +%Y-%m-%d-%H%M%S).tgz"; tmp="$new.part"; running=$(docker inspect -f '{{.State.Running}}' "$C" 2>/dev/null)
# The server pauses itself when empty. Talking to it wakes it, and .skip-pause keeps it awake until we are
# done; otherwise it could freeze while saving is switched off.
nopause=$DATA/.skip-pause; made_nopause=no
cleanup() {
  if [ "$running" = true ]; then
    for try in 1 2 3 4 5; do rcon "save-on" | grep -qi "saving is" && break; [ "$try" = 5 ] && say "WARNING: could not switch saving back on; run: docker exec $C rcon-cli save-on"; sleep 5; done
  fi
  [ "$made_nopause" = yes ] && rm -f "$nopause"
  rm -f "$tmp"
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
if [ "$running" = true ]; then
  [ -e "$nopause" ] || { touch "$nopause"; made_nopause=yes; }
  rcon "save-off" | grep -qi "saving is" || { say "FAILED: the server did not answer"; exit 1; }
  rcon "save-all flush" | grep -qi "saved the game" || { say "FAILED: could not save the world"; exit 1; }
fi
started=$(date +%s)
nice -n 19 ionice -c 3 tar -C "$DATA" --warning=no-file-changed -I 'pigz -p 2' -cf "$tmp" world config; rc=$?
[ "$rc" -le 1 ] || { say "FAILED: tar exit $rc"; exit 1; }   # 1 = a file changed while being read
tar -tzf "$tmp" 2>/dev/null | grep -qx 'world/level.dat' && pigz -t <"$tmp" || { say "FAILED: the backup is not readable"; exit 1; }
touch -d "@$started" "$tmp"   # so play during this backup counts as new next time
mv "$tmp" "$new"; say "ok: $(basename "$new") $(du -h "$new" | cut -f1)"

# Prune
cutoff=$(date -d "-$KEEP_DAYS days" +%Y-%m-%d)
mapfile -t all < <(ls -1 "$OUT" | grep -E '^auto-[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]{6}\.tgz$' | sort -r)
day=""
for i in "${!all[@]}"; do
  f=${all[$i]}; d=${f:5:10}; first_of_day=no; [ "$d" != "$day" ] && first_of_day=yes; day=$d
  [ "$i" -lt "$KEEP_NEWEST" ] && continue
  [ "$first_of_day" = yes ] && [[ ! "$d" < "$cutoff" ]] && continue
  rm -f -- "$OUT/$f" && say "removed old $f"
done
exit 0
