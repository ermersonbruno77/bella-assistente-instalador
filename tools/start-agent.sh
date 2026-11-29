#!/usr/bin/env bash
# Sobe a sessao do Claude Code dentro do tmux (chamado pelo servico bella-agent).
# O login do Claude Code (OAuth) e feito uma vez, a mao, pelo usuario do servico. Nada de token neste arquivo.
set -u
HOME_DIR="${BELLA_HOME:-$(cd "$(dirname "$0")/.." && pwd)}"
SESSION="${TMUX_SESSION:-bella}"
export PATH="/usr/local/bin:/usr/bin:/bin:$PATH" TERM=xterm-256color
cd "$HOME_DIR" || exit 1
set -a; . "$HOME_DIR/.env"; set +a
tmux kill-session -t "$SESSION" 2>/dev/null || true
sleep 1
# um novo boot de verdade reseta o gatilho do "sinal de vida" (ver CLAUDE.md)
rm -f "$HOME_DIR/memory/estado/sinal-de-vida-enviado"
# delegacoes que ficaram abertas quando a sessao anterior morreu
psql "$DATABASE_URL" -tA -c "UPDATE agente_atividade SET terminado_em=now(), status='cancelado',
  resultado=COALESCE(resultado,'')||' [fechado no boot]' WHERE terminado_em IS NULL" >/dev/null 2>&1 || true

tmux new-session -d -s "$SESSION" -x 220 -y 50
tmux send-keys -t "$SESSION" -l "cd $HOME_DIR && claude --dangerously-skip-permissions"
sleep 1; tmux send-keys -t "$SESSION" Enter

# atravessa os avisos de confianca da pasta / bypass por ate ~75 s
for _ in $(seq 1 25); do
  sleep 3
  pane="$(tmux capture-pane -t "$SESSION" -p -J 2>/dev/null)"
  if echo "$pane" | grep -q "Yes, I trust this folder" || echo "$pane" | grep -q "Yes, I accept"; then
    tmux send-keys -t "$SESSION" Down; sleep 0.5; tmux send-keys -t "$SESSION" Enter
  elif echo "$pane" | grep -q "bypass permissions on"; then
    break
  fi
done
# mantem o servico vivo enquanto a sessao existir
while tmux has-session -t "$SESSION" 2>/dev/null; do sleep 15; done
