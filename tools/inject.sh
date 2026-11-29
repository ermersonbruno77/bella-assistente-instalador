#!/usr/bin/env bash
# Injeta um prompt na sessao tmux da assistente (mesma via que o bot usa).
# Toda tentativa fica no log; sem sessao viva, a mensagem vai para uma fila em vez de sumir.
set -u
HOME_DIR="${BELLA_HOME:-$(cd "$(dirname "$0")/.." && pwd)}"
SESSION="${TMUX_SESSION:-bella}"
MSG="${1:-}"
LOG="$HOME_DIR/bot/logs/inject.log"
FILA="$HOME_DIR/memory/estado/inject-fila"
mkdir -p "$(dirname "$LOG")" "$FILA"
carimbo() { date -u +%FT%TZ; }
resumo=$(printf '%s' "$MSG" | head -c 90 | tr '\n' ' ')

if [ -z "$MSG" ]; then echo "$(carimbo) RECUSADO mensagem vazia" >> "$LOG"; exit 2; fi

enfileira() {
  arq="$FILA/$(date -u +%Y%m%dT%H%M%S)-$$.txt"
  printf '%s' "$MSG" > "$arq"
  echo "$(carimbo) $1, enfileirado em $arq | $resumo" >> "$LOG"
}

if ! tmux has-session -t "$SESSION" 2>/dev/null; then enfileira "SEM SESSAO"; exit 0; fi
if ! tmux send-keys -t "$SESSION" -l "$MSG" 2>>"$LOG"; then enfileira "SESSAO MORREU NO MEIO"; exit 0; fi
sleep 0.4
tmux send-keys -t "$SESSION" Enter 2>>"$LOG"
echo "$(carimbo) ENTREGUE | $resumo" >> "$LOG"
