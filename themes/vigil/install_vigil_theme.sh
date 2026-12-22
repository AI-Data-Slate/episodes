#!/usr/bin/env bash
set -euo pipefail

# Install the Vigil theme (skin + animated desktop plugin) for Hermes Agent.
#
# Usage: ./install_vigil_theme.sh [--dry-run] [--select] [--skip-plugin] [--hermes-home PATH]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
DRY_RUN=0
SELECT=0
SKIP_PLUGIN=0

usage() { sed -n '4,6p' "$0" | sed 's/^# \{0,1\}//'; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)     DRY_RUN=1; shift ;;
    --select)      SELECT=1; shift ;;
    --skip-plugin) SKIP_PLUGIN=1; shift ;;
    --hermes-home) HERMES_HOME="${2:?missing value for --hermes-home}"; shift 2 ;;
    -h|--help)     usage; exit 0 ;;
    *)             echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done
export HERMES_HOME

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then printf '[dry-run]'; printf ' %q' "$@"; printf '\n'; else "$@"; fi
}

BACKUP_DIR="$HERMES_HOME/backups/vigil-theme-$(date +%Y%m%d-%H%M%S)"

install_file() { # source, destination
  if [[ -f "$2" ]] && ! cmp -s "$1" "$2"; then
    run mkdir -p "$BACKUP_DIR"
    run cp "$2" "$BACKUP_DIR/"
    [[ "$DRY_RUN" -eq 1 ]] || echo "[backup] $2 -> $BACKUP_DIR"
  fi
  run mkdir -p "$(dirname "$2")"
  run cp "$1" "$2"
  [[ "$DRY_RUN" -eq 1 ]] || echo "[install] $2"
}

install_file "$SCRIPT_DIR/vigil.yaml" "$HERMES_HOME/skins/vigil.yaml"
if [[ "$SKIP_PLUGIN" -eq 0 ]]; then
  install_file "$SCRIPT_DIR/vigil-theme/plugin.js" "$HERMES_HOME/desktop-plugins/vigil-theme/plugin.js"
fi

if [[ "$SELECT" -eq 1 ]]; then
  if command -v hermes >/dev/null 2>&1; then
    run hermes config set display.skin vigil
  else
    echo "[warn] hermes is not on PATH. Select the theme with: hermes config set display.skin vigil" >&2
  fi
fi
