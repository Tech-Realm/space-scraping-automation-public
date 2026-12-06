#!/bin/sh
# Serve a fixture folder on a free localhost port and run a command with $URL set.
# usage: sh code/with_local_site.sh <dir> <command...>
set -eu
dir="$1"; shift
port=$(python3 -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1])')
python3 -m http.server "$port" --bind 127.0.0.1 --directory "$dir" >/dev/null 2>&1 &
pid=$!; trap 'kill $pid 2>/dev/null' EXIT
i=0; until curl -s -o /dev/null "http://127.0.0.1:$port/"; do i=$((i+1)); [ $i -gt 50 ] && exit 1; sleep 0.1; done
URL="http://127.0.0.1:$port/" sh -c "$*"
