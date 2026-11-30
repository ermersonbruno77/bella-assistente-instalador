#!/usr/bin/env bash
# Saude da memoria: banco + servico de busca + arquivos de memoria. Aciona a assistente so se achar problema.
set -u
HOME_DIR="${BELLA_HOME:-$(cd "$(dirname "$0")/../.." && pwd)}"
LOG="$HOME_DIR/logs/saude-memoria.log"; mkdir -p "$(dirname "$LOG")"
set -a; . "$HOME_DIR/.env"; set +a
alertas=""
add() { alertas="$alertas$1\n"; }

curl -s -m 10 -o /dev/null -X POST http://127.0.0.1:${MEM_PORT:-3007}/search -H 'Content-Type: application/json' \
  -d '{"query":"teste","limit":1}' || add "servico de busca (porta ${MEM_PORT:-3007}) nao responde"
n=$(psql "$DATABASE_URL" -tA -c "SELECT count(*) FROM conversation_history WHERE created_at > now() - interval '2 days'" 2>/dev/null || echo erro)
[ "$n" = "erro" ] && add "banco inacessivel"
sem=$(psql "$DATABASE_URL" -tA -c "SELECT count(*) FROM conversation_history WHERE embedding IS NULL" 2>/dev/null || echo 0)
[ "${sem:-0}" -gt 200 ] && add "$sem mensagens sem embedding (consolidate-conversations travado?)"
for f in knowledge/user/USER.md memory/decisions.md memory/projects.md memory/pending.md; do
  [ -s "$HOME_DIR/$f" ] || add "arquivo vazio ou ausente: $f"
done
echo "$(date '+%F %T') ${alertas:-ok}" >> "$LOG"
[ -n "$alertas" ] && "$HOME_DIR/tools/inject.sh" "[sistema] Monitor de memoria achou problema. Avalie, conserte se der e explique ao dono com suas palavras: $(printf '%b' "$alertas" | tr '\n' ' ')"
exit 0
