#!/usr/bin/env bash
# Back up a folder into a dated archive and keep the newest few.
set -euo pipefail

SOURCE_DIR="${1:-$HOME/projects}"
BACKUP_DIR="${BACKUP_DIR:-$HOME/backups}"
KEEP=7
STAMP="$(date +%Y-%m-%d_%H%M)"

log() {
  local level="$1"; shift
  printf '[%s] %-5s %s\n' "$(date +%T)" "$level" "$*"
}

cleanup_old() {
  local count
  count=$(ls -1 "$BACKUP_DIR"/*.tar.gz 2>/dev/null | wc -l)
  if (( count > KEEP )); then
    ls -1t "$BACKUP_DIR"/*.tar.gz | tail -n +$((KEEP + 1)) | while read -r old; do
      log INFO "removing $old"
      rm -f -- "$old"
    done
  fi
}

if [[ ! -d "$SOURCE_DIR" ]]; then
  log ERROR "source folder not found: $SOURCE_DIR"
  exit 1
fi

mkdir -p "$BACKUP_DIR"
archive="$BACKUP_DIR/backup_$STAMP.tar.gz"

log INFO "backing up $SOURCE_DIR"
tar --exclude='node_modules' --exclude='.git' -czf "$archive" -C "$(dirname "$SOURCE_DIR")" "$(basename "$SOURCE_DIR")"

size=$(du -h "$archive" | cut -f1)
log INFO "wrote $archive ($size)"

cleanup_old
log INFO "done"
