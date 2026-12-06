#!/bin/sh
# Screenshot ONE slide fast (for fix → look → fix loops). Each call uses its own Chrome
# profile dir, so it is safe to run in parallel:
#   seq 1 40 | xargs -P 8 -I{} sh tools/shot.sh {} /tmp/shots "$PWD"
# usage: shot.sh <slide-number> <outdir> <deckdir (absolute)>
n=$(printf %03d "$1")
mkdir -p "$2" "$2/.chr"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --user-data-dir="$2/.chr/$1" --window-size=1280,720 --virtual-time-budget=4000 \
  --screenshot="$2/s-$n.png" "file://$3/index.html?shot#$1" >/dev/null 2>&1
