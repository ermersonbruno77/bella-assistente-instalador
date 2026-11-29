# Etapa 2: usuario do servico, pastas e copia dos arquivos do repositorio
etapa_executar() {
  if ! id "$BELLA_USER" >/dev/null 2>&1; then
    run useradd --system --create-home --home-dir "/home/$BELLA_USER" --shell /bin/bash "$BELLA_USER"
  fi
  run install -d -m 750 -o "$BELLA_USER" -g "$BELLA_USER" "$BELLA_HOME"
  for d in bot memory/estado knowledge/soul knowledge/user tools workspace logs backups .claude tts maestro; do
    run install -d -m 750 -o "$BELLA_USER" -g "$BELLA_USER" "$BELLA_HOME/$d"
  done
  # codigo (sobrescreve ferramentas; NUNCA toca em memory/, knowledge/, .env)
  run rsync -a --chown="$BELLA_USER":"$BELLA_USER" --exclude='__pycache__' "$REPO_DIR/bot/" "$BELLA_HOME/bot/"
  run rsync -a --chown="$BELLA_USER":"$BELLA_USER" --exclude='__pycache__' "$REPO_DIR/tools/" "$BELLA_HOME/tools/"
  run rsync -a --chown="$BELLA_USER":"$BELLA_USER" "$REPO_DIR/maestro/" "$BELLA_HOME/maestro/"
  run rsync -a "$REPO_DIR/database/" "$BELLA_HOME/database/"
  run find "$BELLA_HOME/tools" "$BELLA_HOME/bot" -name '*.sh' -exec chmod 755 {} +
  run find "$BELLA_HOME/tools" -name '*.py' -exec chmod 755 {} +
  run chmod 755 "$BELLA_HOME/bot/bot.py" "$BELLA_HOME/bot/consolidate-conversations.py"
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  id "$BELLA_USER" >/dev/null || die "usuario $BELLA_USER nao existe"
  [ -f "$BELLA_HOME/bot/bot.py" ] && [ -f "$BELLA_HOME/tools/promessas.py" ] || die "arquivos nao copiados"
}
