#!/usr/bin/env bash
# HEX-M bootstrap for Termux and Debian PRoot.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

if [ -f SHA256SUMS ]; then sha256sum -c --quiet SHA256SUMS || { echo "Integrity check failed."; exit 1; }; fi

if [ -f /etc/debian_version ]; then
  [ "$(id -u)" = 0 ] || { echo "Run as the PRoot root user (HEX-M never uses sudo)."; exit 1; }
  PY=python3; BIN=/usr/local/bin; pm() { apt-get update && apt-get install -y "$@"; }; pypkgs="python3 python3-venv"
elif [[ "${PREFIX:-}" == *com.termux* ]]; then
  PY=python; BIN="$PREFIX/bin"; pm() { pkg install -y "$@"; }; pypkgs="python python-pip"
else
  echo "Unsupported: needs Termux or Debian."; exit 1
fi

echo "uname: $(uname -m) | dpkg: $(dpkg --print-architecture) | ABIs: $(getprop ro.product.cpu.abilist 2>/dev/null || echo n/a)"
need=()
command -v "$PY" >/dev/null || need+=($pypkgs)
command -v git >/dev/null || need+=(git)
[ ${#need[@]} -eq 0 ] || pm "${need[@]}"

"$PY" main.py --bootstrap
if [ ! -e "$BIN/hexm" ]; then
  printf '#!%s\nexec %s "%s/main.py" "$@"\n' "$(command -v bash)" "$PY" "$PWD" > "$BIN/hexm"
  chmod +x "$BIN/hexm"
fi
exec "$PY" main.py
