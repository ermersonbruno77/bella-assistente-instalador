#!/usr/bin/env bash
# Healthcheck (cron a cada 2 min): reinicia servico parado. Nao envia texto ao Telegram.
# Reinicio usa "sudo -n systemctl", liberado so para estas unidades em /etc/sudoers.d/ (ver install/05).
set -u
HOME_DIR="${BELLA_HOME:-$(cd "$(dirname "$0")/.." && pwd)}"
SLUG="$(grep -m1 "^BELLA_SLUG=" "$HOME_DIR/.env" 2>/dev/null | cut -d= -f2-)"; SLUG="${SLUG:-bella}"
SESSION="${TMUX_SESSION:-$SLUG}"
LOG="$HOME_DIR/bot/logs/healthcheck.log"
mkdir -p "$(dirname "$LOG")"
log() { echo "[$(date '+%F %T')] $*" >> "$LOG"; }
restart() { log "ALERTA: $1. Reiniciando $2"; sudo -n systemctl restart "$2" 2>>"$LOG"; }

systemctl is-active --quiet ${SLUG}-bot    || restart "bot parado" ${SLUG}-bot
systemctl is-active --quiet ${SLUG}-memory || restart "memory API parada" ${SLUG}-memory
systemctl is-active --quiet ${SLUG}-agent  || restart "sessao do Claude parada" ${SLUG}-agent
tmux has-session -t "$SESSION" 2>/dev/null || restart "sessao tmux $SESSION ausente" ${SLUG}-agent

# mensagens presas (.failed): reenfileira quando o Telegram volta
if ls "$HOME_DIR"/bot/outbox/*.failed >/dev/null 2>&1; then
  TOK=$(grep '^TELEGRAM_BOT_TOKEN=' "$HOME_DIR/.env" | cut -d= -f2- | tr -d '"')
  CODE=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "https://api.telegram.org/bot$TOK/getMe")
  if [ "$CODE" = "200" ]; then
    for ff in "$HOME_DIR"/bot/outbox/*.failed; do
      [ -e "$ff" ] || continue
      python3 - "$ff" <<'PY' && rm -f "$ff"
import json, sys
p = sys.argv[1]; d = json.load(open(p)); d.pop('_retries', None)
open(p[:-len('.failed')] + '.json', 'w').write(json.dumps(d, ensure_ascii=False))
PY
    done
    log "outbox: mensagens presas reenfileiradas"
  fi
fi

# a assistente esta RESPONDENDO? (nao so de pe): mensagem sem resposta ha 15+ min e transcript parado
IN="$HOME_DIR/bot/inbox"; OUT="$HOME_DIR/bot/sent"
last_in=$(ls -t "$IN"/*.json 2>/dev/null | head -1)
if [ -n "${last_in:-}" ]; then
  last_out=$(ls -t "$OUT"/*.json 2>/dev/null | head -1)
  now=$(date +%s); t_in=$(stat -c %Y "$last_in"); t_out=0
  [ -n "${last_out:-}" ] && t_out=$(stat -c %Y "$last_out")
  up=$(( now - $(date -d "$(systemctl show -p ActiveEnterTimestamp --value ${SLUG}-agent)" +%s 2>/dev/null || echo "$now") ))
  tr=$(ls -t "$HOME"/.claude/projects/*/*.jsonl 2>/dev/null | head -1)
  quieta=999999; [ -n "${tr:-}" ] && quieta=$(( now - $(stat -c %Y "$tr") ))
  if [ "$t_in" -gt "$t_out" ] && [ $(( now - t_in )) -gt 900 ] && [ "$up" -gt 1200 ] && [ "$quieta" -gt 300 ]; then
    restart "assistente muda: mensagem sem resposta ha $(( (now - t_in) / 60 )) min" ${SLUG}-agent
  fi
fi
log "ok"
