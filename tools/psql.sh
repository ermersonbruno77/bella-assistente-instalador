#!/usr/bin/env bash
# Atalho: abre o psql no banco da assistente lendo DATABASE_URL do .env (sem expor a senha na linha de comando).
# Uso: tools/psql.sh -tA -c "SELECT 1"
HOME_DIR="${BELLA_HOME:-$(cd "$(dirname "$0")/.." && pwd)}"
set -a; . "$HOME_DIR/.env"; set +a
exec psql "$DATABASE_URL" "$@"
