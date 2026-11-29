# Etapa 8: crontab do usuario do servico (a partir de cron/crontab.reference)
etapa_executar() {
  local tmp; tmp="$(mktemp)"
  if [ "$DRY_RUN" = 1 ]; then say "[dry-run] instalaria o crontab de referencia para $BELLA_USER"; rm -f "$tmp"; return 0; fi
  python3 "$REPO_DIR/install/render.py" "$REPO_DIR/cron/crontab.reference" > "$tmp"
  crontab -u "$BELLA_USER" "$tmp"; rm -f "$tmp"
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  crontab -u "$BELLA_USER" -l | grep -q 'consolidate-conversations' || die "crontab nao instalado"
}
