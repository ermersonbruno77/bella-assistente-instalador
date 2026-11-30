#!/usr/bin/env bash
# Grava o token do bot no .env do servidor (600) SEM passar pelo chat nem pela linha de comando.
# Rode no SEU terminal:  sudo ./install/definir-token.sh
set -euo pipefail
[ "$(id -u)" -eq 0 ] || { echo "rode com sudo" >&2; exit 1; }
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export REPO_DIR DRY_RUN=0
BELLA_SLUG="${BELLA_SLUG:-bella}"
export BELLA_HOME="${BELLA_HOME:-/opt/${BELLA_SLUG}}"
export BELLA_USER="${BELLA_USER:-$BELLA_SLUG}"
# shellcheck source=lib.sh
. "$REPO_DIR/install/lib.sh"
[ -f "$BELLA_HOME/.env" ] || die "instale primeiro (sudo ./install.sh --yes --token-depois)"
read -r -s -p "Cole o token do bot (nao aparece na tela): " TELEGRAM_BOT_TOKEN; echo
valida_token "$TELEGRAM_BOT_TOKEN" || die "o Telegram recusou este token. Copie de novo, inteiro, do BotFather."
export TELEGRAM_BOT_TOKEN
FORCE=1 env_set TELEGRAM_BOT_TOKEN
systemctl restart ${BELLA_SLUG}-bot 2>/dev/null || true
ok "token gravado em $BELLA_HOME/.env (600). Se o bot ainda nao existe como servico, rode: sudo ./install.sh --from 7"
