#!/usr/bin/env bash
# Live test of the hotkey on Linux: a private X display, the real espanso daemon with these matches,
# a terminal running `cat > out.txt`, and xdotool typing the trigger like a person would.
# Usage: ESPANSO=/path/to/espanso bash live_test.sh
set -euo pipefail
ESPANSO=${ESPANSO:-espanso}; DISP=${DISP:-:77}
T=$(mktemp -d); export HOME=$T XDG_CONFIG_HOME=$T/.config XDG_RUNTIME_DIR=$T/run; mkdir -p $XDG_CONFIG_HOME/espanso $XDG_RUNTIME_DIR; chmod 700 $XDG_RUNTIME_DIR
cp -r "$(dirname "$0")/espanso/"* $XDG_CONFIG_HOME/espanso/
Xvfb $DISP -screen 0 1280x800x24 +extension RECORD >/dev/null 2>&1 & XV=$!
export DISPLAY=$DISP; sleep 1
cleanup() { kill ${TERMPID:-} ${DAEMON:-} $XV 2>/dev/null || true; pkill -f "espanso.*worker" -U $(id -u) 2>/dev/null || true; }
trap cleanup EXIT
$ESPANSO daemon > $T/daemon.log 2>&1 & DAEMON=$!
sleep 4
dbus-run-session -- xfce4-terminal --disable-server -x sh -c "cat > $T/out.txt" >/dev/null 2>&1 & TERMPID=$!
sleep 3
WID=$(xdotool search --sync --onlyvisible --class xfce4-terminal | head -1); xdotool windowactivate --sync $WID 2>/dev/null || xdotool windowfocus --sync $WID
for trig in ";meta" ";final"; do
  xdotool type --delay 120 "$trig"; sleep 3; xdotool key Return; sleep 1
done
xdotool key ctrl+d; sleep 1
echo "--- typed ';meta' and ';final' into a terminal; it received:"; cat $T/out.txt
grep -qx "I want a prompt that <rough idea>. Before writing it, ask me up to 5 clarifying questions. Questions only." $T/out.txt
grep -qx "Now write the final prompt using Goal, Context, Output, Boundaries." $T/out.txt
echo "HOTKEY OK: both triggers expanded by espanso $($ESPANSO --version | cut -d' ' -f2)"
