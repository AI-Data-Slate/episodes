#!/usr/bin/env bash
set -euo pipefail

# Install Nine (Os Capitis IX) pet + optional Nine Companion desktop plugin for Hermes.
#
# Usage:
#   ./install_nine_pet.sh [--dry-run] [--rebuild] [--plate PATH] [--rig PATH]
#                         [--skip-pet] [--skip-plugin] [--select] [--scale 0.90]
#                         [--hermes-home PATH] [--rollback BACKUP_DIR]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
PLATE=""
RIG=""
SCALE=""
REBUILD=0
SELECT=0
DRY_RUN=0
SKIP_PET=0
SKIP_PLUGIN=0
ROLLBACK_DIR=""

usage() {
  sed -n '3,9p' "$0" | sed 's/^# \{0,1\}//'
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)      DRY_RUN=1; shift ;;
    --rebuild)      REBUILD=1; shift ;;
    --select)       SELECT=1; shift ;;
    --skip-pet)     SKIP_PET=1; shift ;;
    --skip-plugin)  SKIP_PLUGIN=1; shift ;;
    --scale)        SCALE="${2:?missing value for --scale}"; shift 2 ;;
    --plate)        PLATE="${2:?missing value for --plate}"; shift 2 ;;
    --rig)          RIG="${2:?missing value for --rig}"; shift 2 ;;
    --hermes-home)  HERMES_HOME="${2:?missing value for --hermes-home}"; shift 2 ;;
    --rollback)     ROLLBACK_DIR="${2:?missing value for --rollback}"; shift 2 ;;
    -h|--help)      usage; exit 0 ;;
    *)              echo "Unknown option: $1" >&2; usage; exit 2 ;;
  esac
done

PET_DEST="$HERMES_HOME/pets/nine"
PLUGIN_DEST="$HERMES_HOME/desktop-plugins/nine-companion"
TS="$(date +%Y%m%d-%H%M%S)"
BACKUP_DIR="$HERMES_HOME/backups/nine-pet-$TS"

run_cmd() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    printf '[dry-run] %q' "$1"
    shift
    for arg in "$@"; do printf ' %q' "$arg"; done
    printf '\n'
  else
    "$@"
  fi
}

if [[ -n "$ROLLBACK_DIR" ]]; then
  if [[ ! -d "$ROLLBACK_DIR" ]]; then
    echo "[error] Backup directory not found: $ROLLBACK_DIR" >&2
    exit 1
  fi
  echo "[rollback] Restoring $ROLLBACK_DIR -> $PET_DEST"
  run_cmd mkdir -p "$PET_DEST"
  run_cmd cp -a "$ROLLBACK_DIR/." "$PET_DEST/"
  if command -v hermes >/dev/null 2>&1; then
    run_cmd hermes pets doctor
  fi
  exit 0
fi

if [[ "$SKIP_PET" -eq 0 ]]; then
  if [[ -d "$PET_DEST" ]]; then
    echo "[1/3] Backing up existing Nine pet -> $BACKUP_DIR"
    run_cmd mkdir -p "$BACKUP_DIR"
    run_cmd cp -a "$PET_DEST/." "$BACKUP_DIR/"
  else
    echo "[1/3] No existing $PET_DEST found; skipping backup"
  fi

  if [[ "$REBUILD" -eq 1 ]]; then
    echo "[2/3] Rebuilding Nine v2 spritesheet and installing"
    BUILD_ARGS=(python3 "$SCRIPT_DIR/build_nine_pet_v2.py" --hermes-home "$HERMES_HOME" --install)
    if [[ -n "$PLATE" ]]; then BUILD_ARGS+=(--plate "$PLATE"); fi
    if [[ -n "$RIG" ]]; then BUILD_ARGS+=(--rig "$RIG"); fi
    run_cmd "${BUILD_ARGS[@]}"
  else
    echo "[2/3] Installing prebuilt spritesheet.webp + pet.json -> $PET_DEST"
    run_cmd mkdir -p "$PET_DEST"
    run_cmd cp "$SCRIPT_DIR/spritesheet.webp" "$PET_DEST/spritesheet.webp"
    run_cmd cp "$SCRIPT_DIR/pet.json" "$PET_DEST/pet.json"
  fi

  if [[ "$SELECT" -eq 1 ]] && command -v hermes >/dev/null 2>&1; then
    run_cmd hermes pets select nine
  fi
  if [[ -n "$SCALE" ]] && command -v hermes >/dev/null 2>&1; then
    run_cmd hermes pets scale "$SCALE"
  fi
else
  echo "[1-2/3] Skipping pet install (--skip-pet)"
fi

if [[ "$SKIP_PLUGIN" -eq 0 ]]; then
  echo "[3/3] Installing desktop plugin -> $PLUGIN_DEST/plugin.js"
  run_cmd mkdir -p "$PLUGIN_DEST"
  run_cmd cp "$SCRIPT_DIR/nine-companion/plugin.js" "$PLUGIN_DEST/plugin.js"
  echo "      In Hermes Desktop, run Cmd/Ctrl+K -> 'Reload desktop plugins' if it does not hot-reload."
else
  echo "[3/3] Skipping plugin install (--skip-plugin)"
fi

if command -v hermes >/dev/null 2>&1; then
  run_cmd hermes pets doctor
fi

if [[ -d "$PET_DEST" ]] && [[ "$SKIP_PET" -eq 0 ]]; then
  echo "[done] Rollback previous Nine pet with: $0 --rollback \"$BACKUP_DIR\""
fi
