#!/usr/bin/env bash
# Instalador da Bella (assistente pessoal 24h). Roda NO SERVIDOR do usuario (Ubuntu 22.04), como root/sudo.
#
#   sudo ./install.sh                 instala tudo, perguntando so o necessario
#   sudo ./install.sh --dry-run       mostra o que faria, sem alterar nada
#   sudo ./install.sh --only 4,5      roda so as etapas indicadas
#   sudo ./install.sh --from 6        retoma a partir de uma etapa
#   sudo ./install.sh --yes --token-depois   sem perguntas; o token do bot e informado depois,
#                                     no SEU terminal, com install/definir-token.sh
#   ./install.sh --help
#
# Parametros (variavel de ambiente OU pergunta interativa; NUNCA gravados no repositorio):
#   OWNER_NAME, ASSISTANT_NAME, TELEGRAM_BOT_TOKEN, OWNER_TELEGRAM_ID
#   opcionais: BELLA_SLUG (padrao bella), BELLA_HOME, BELLA_USER, LANGUAGE (pt-BR), TIMEZONE (America/Sao_Paulo)
# Tudo e gravado so em $BELLA_HOME/.env (permissao 600) no servidor do usuario.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export REPO_DIR
DRY_RUN=0; ONLY=""; FROM=1; ASSUME_YES=0; TOKEN_DEPOIS=0

while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY_RUN=1 ;;
    --yes|-y)  ASSUME_YES=1 ;;
    --token-depois) TOKEN_DEPOIS=1 ;;  # nao pede o token do bot agora (use install/definir-token.sh no seu terminal)
    --only)    ONLY="${2:-}"; shift ;;
    --from)    FROM="${2:-1}"; shift ;;
    -h|--help) sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "opcao desconhecida: $1" >&2; exit 2 ;;
  esac
  shift
done
export DRY_RUN ASSUME_YES TOKEN_DEPOIS

# shellcheck source=install/lib.sh
. "$REPO_DIR/install/lib.sh"

[ "$DRY_RUN" = 1 ] || require_root
check_ubuntu
coleta_parametros
carrega_env_existente

ETAPAS=(
  "01-sistema.sh:Pacotes do sistema"
  "02-usuario-e-pastas.sh:Usuario e pastas"
  "03-node-claude.sh:Node 22 e Claude Code"
  "04-postgres.sh:Postgres 16 e pgvector"
  "05-python.sh:Python, busca semantica, voz e navegador"
  "06-configuracao.sh:Configuracao (.env, CLAUDE.md, memoria, agentes, skills)"
  "07-servicos.sh:Servicos systemd"
  "08-cron.sh:Rotinas (cron)"
  "09-login-e-teste.sh:Login do Claude e teste ponta a ponta"
)

n=0
for item in "${ETAPAS[@]}"; do
  n=$((n+1)); arq="${item%%:*}"; nome="${item#*:}"
  [ "$n" -ge "$FROM" ] || continue
  if [ -n "$ONLY" ] && ! echo ",$ONLY," | grep -q ",$n,"; then continue; fi
  titulo "Etapa $n: $nome"
  # shellcheck disable=SC1090
  . "$REPO_DIR/install/$arq"
  etapa_executar
  etapa_verificar
  ok "Etapa $n concluida"
done

titulo "Instalacao concluida"
[ "$DRY_RUN" = 1 ] && say "(modo --dry-run: nada foi alterado)" || say "Mande uma mensagem ao seu bot no Telegram."
