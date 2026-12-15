#!/usr/bin/env bash
# Runs the WikiDump UE4SS mod once: installs it, starts the game without a window (-nullrhi),
# waits for the dump, then closes the game, removes the mod and restores the saves if they changed.
# Needs Git Bash on Windows, Steam running, and UE4SS installed in the game.
#   tools/run_dump.sh [timeout-seconds]
#   GAME="/d/SteamLibrary/steamapps/common/Crab Champions" tools/run_dump.sh    # other install folder
set -uo pipefail
TIMEOUT="${1:-900}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
GAME="${GAME:-/c/Program Files (x86)/Steam/steamapps/common/Crab Champions}"
WIN64="$GAME/CrabChampions/Binaries/Win64"
UE="$WIN64/ue4ss"
MOD="$UE/Mods/WikiDump"
OUT="$ROOT/raw/dump"
SAVES="$LOCALAPPDATA/CrabChampions/Saved/SaveGames"
SAVEBAK="$ROOT/raw/savebackup"
LOGFILE="$UE/UE4SS.log"

if tasklist | grep -qi "CrabChampions"; then echo "Crab Champions is already running - not touching it" >&2; exit 2; fi

rm -rf "$SAVEBAK"; mkdir -p "$SAVEBAK" "$OUT"; cp -a "$SAVES/." "$SAVEBAK/"
ls "$UE" > "$ROOT/raw/ue4ss_before.txt"

cleanup() {
  taskkill //IM CrabChampions-Win64-Shipping.exe //F >/dev/null 2>&1
  taskkill //IM CrabChampions.exe //F >/dev/null 2>&1
  taskkill //IM CrashReportClient.exe //F >/dev/null 2>&1
  sleep 3
  rm -rf "$MOD"
  # Move any dump folders UE4SS created out of the game folder.
  for d in $(ls "$UE"); do
    if ! grep -qx "$d" "$ROOT/raw/ue4ss_before.txt"; then
      rm -rf "$ROOT/raw/$d"; mv "$UE/$d" "$ROOT/raw/$d" && echo "moved $d to raw/"
    fi
  done
  if ! diff -rq "$SAVES" "$SAVEBAK" >/dev/null 2>&1; then
    echo "saves changed - restoring backup"; rm -rf "$SAVES"; mkdir -p "$SAVES"; cp -a "$SAVEBAK/." "$SAVES/"
  fi
  cp "$LOGFILE" "$ROOT/raw/UE4SS.log" 2>/dev/null
}
trap cleanup EXIT

rm -rf "$MOD"; mkdir -p "$MOD/Scripts"
cp "$ROOT/tools/WikiDump/Scripts/"*.lua "$MOD/Scripts/"
printf '%s/\n' "$(cygpath -m "$OUT")" > "$MOD/Scripts/OUTDIR"
: > "$MOD/enabled.txt"
rm -f "$OUT/done.txt"
: > "$LOGFILE"

( cd "$WIN64" && SteamAppId=774801 SteamGameId=774801 ./CrabChampions-Win64-Shipping.exe -nullrhi -nosound -unattended >/dev/null 2>&1 & )

result=timeout
for i in $(seq 1 $((TIMEOUT / 3))); do
  sleep 3
  if [ -f "$OUT/done.txt" ]; then result=ok; break; fi
  if ! tasklist | grep -qi "CrabChampions-Win64"; then
    [ "$i" -gt 10 ] && { result=exited; break; }
  fi
done
echo "result: $result"
grep -a "WikiDump" "$LOGFILE" | tail -15
sleep 5
[ "$result" = ok ]
