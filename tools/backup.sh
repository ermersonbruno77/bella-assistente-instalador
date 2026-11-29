#!/usr/bin/env bash
# Backup diario: dump do banco + memoria + conhecimento + agentes + skills, em $BELLA_HOME/backups.
# Guarda os ultimos 14. Cifra com gpg simetrico se BACKUP_PASSPHRASE_FILE apontar para um arquivo (600).
# Copiar o resultado para FORA do servidor e responsabilidade de quem instala (rsync/rclone/etc.).
set -euo pipefail
HOME_DIR="${BELLA_HOME:-$(cd "$(dirname "$0")/.." && pwd)}"
set -a; . "$HOME_DIR/.env"; set +a
DEST="$HOME_DIR/backups"; mkdir -p "$DEST"; chmod 700 "$DEST"
TMP=$(mktemp -d "$DEST/.tmp.XXXXXX"); trap 'rm -rf "$TMP"' EXIT
STAMP=$(date +%Y%m%d-%H%M)
pg_dump "$DATABASE_URL" -Fc -f "$TMP/banco.dump"
tar -C "$HOME_DIR" -czf "$DEST/bella-$STAMP.tar.gz" --exclude='workspace' --exclude='backups' --exclude='venv' \
    --exclude='.secrets' --exclude='node_modules' memory knowledge .claude CLAUDE.md -C "$TMP" banco.dump
if [ -n "${BACKUP_PASSPHRASE_FILE:-}" ] && [ -f "$BACKUP_PASSPHRASE_FILE" ]; then
  gpg --batch --yes --pinentry-mode loopback --passphrase-file "$BACKUP_PASSPHRASE_FILE" -c "$DEST/bella-$STAMP.tar.gz"
  rm -f "$DEST/bella-$STAMP.tar.gz"
fi
chmod 600 "$DEST"/bella-"$STAMP"* ; ls -1t "$DEST"/bella-* | tail -n +15 | xargs -r rm -f
echo "backup ok: bella-$STAMP"
