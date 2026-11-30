# Etapa 6: .env (600), CLAUDE.md, memoria modelo, agentes, skills e hooks
etapa_executar() {
  export WHISPER_MODEL=small WHISPER_LANGUAGE="${LANGUAGE%%-*}" PIPER_VOICE="${PIPER_VOICE:-pt_BR-faber-medium}" TTS_ORDER=piper DEBOUNCE_SECONDS=8
  export ALLOWED_USERS="$OWNER_TELEGRAM_ID"
  # grava so o que ainda nao existe (nao sobrescreve ajustes do usuario); o token vai direto para o .env 600
  env_set BELLA_HOME BELLA_SLUG MEM_PORT BELLA_USER TMUX_SESSION OWNER_NAME ASSISTANT_NAME LANGUAGE TIMEZONE \
          OWNER_TELEGRAM_ID ALLOWED_USERS DEBOUNCE_SECONDS WHISPER_MODEL WHISPER_LANGUAGE PIPER_VOICE TTS_ORDER
  [ -z "${TELEGRAM_BOT_TOKEN:-}" ] || env_set TELEGRAM_BOT_TOKEN

  # CLAUDE.md e arquivos modelo: so criam se nao existirem (nunca sobrescrevem memoria do usuario)
  [ -f "$BELLA_HOME/CLAUDE.md" ] && say "CLAUDE.md ja existe: mantido" || render "$REPO_DIR/templates/CLAUDE.md.tmpl" "$BELLA_HOME/CLAUDE.md" 644
  [ -f "$BELLA_HOME/CONCISAO.md" ] || render "$REPO_DIR/templates/CONCISAO.md.tmpl" "$BELLA_HOME/CONCISAO.md" 644
  local f rel
  while IFS= read -r f; do
    rel="${f#$REPO_DIR/templates/}"; rel="${rel%.tmpl}"
    case "$rel" in CLAUDE.md|CONCISAO.md) continue ;; esac
    [ -f "$BELLA_HOME/$rel" ] || render "$f" "$BELLA_HOME/$rel" 644
  done < <(find "$REPO_DIR/templates/memory" "$REPO_DIR/templates/knowledge" -type f -name '*.tmpl' 2>/dev/null | sort)

  # agentes e skills (placeholders trocados; as skills sao opcionais e vao inteiras, apague as que nao quiser). Reexecutar atualiza as fichas: personalize em claude/ do repo
  while IFS= read -r f; do
    rel="${f#$REPO_DIR/claude/}"; rel="${rel%.tmpl}"
    case "$rel" in settings.json) continue ;; esac
    render "$f" "$BELLA_HOME/.claude/$rel" 644
  done < <(find "$REPO_DIR/claude" -type f | sort)
  render "$REPO_DIR/claude/settings.json" "$BELLA_HOME/.claude/settings.json" 644
  run chown -R "$BELLA_USER":"$BELLA_USER" "$BELLA_HOME/.claude" "$BELLA_HOME/memory" "$BELLA_HOME/knowledge"
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  [ "$(stat -c %a "$BELLA_HOME/.env")" = 600 ] || die ".env sem permissao 600"
  grep -q '{{' "$BELLA_HOME/CLAUDE.md" && die "CLAUDE.md ficou com placeholder sem trocar"
  ls "$BELLA_HOME/.claude/agents/"*.md >/dev/null || die "agentes nao copiados"
}
