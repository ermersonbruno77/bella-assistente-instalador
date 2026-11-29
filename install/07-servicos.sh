# Etapa 7: unidades systemd e sudoers restrito
etapa_executar() {
  local u
  for u in bot memory agent tarefas vigia; do
    render "$REPO_DIR/systemd/bella-$u.service.tmpl" "/etc/systemd/system/bella-$u.service" 644
  done
  render "$REPO_DIR/systemd/sudoers-bella.tmpl" "/etc/sudoers.d/bella" 440
  [ "$DRY_RUN" = 1 ] || visudo -cf /etc/sudoers.d/bella >/dev/null || { rm -f /etc/sudoers.d/bella; die "sudoers invalido"; }
  run systemctl daemon-reload
  run systemctl enable bella-memory bella-bot bella-tarefas bella-agent bella-vigia
  # a sessao do Claude (bella-agent) so sobe na etapa 9, depois do login
  run systemctl restart bella-memory
  [ "$DRY_RUN" = 1 ] || for _ in $(seq 1 60); do curl -fs http://127.0.0.1:3007/health >/dev/null && break; sleep 2; done
  run systemctl restart bella-tarefas
  if [ "$DRY_RUN" = 1 ] || grep -q '^TELEGRAM_BOT_TOKEN=.' "$BELLA_HOME/.env"; then
    [ "$DRY_RUN" = 1 ] || valida_token "$(grep '^TELEGRAM_BOT_TOKEN=' "$BELLA_HOME/.env" | cut -d= -f2-)" || die "o Telegram recusou o token (copiou inteiro? veja PASSO-A-PASSO-BOT-TELEGRAM.md)"
    run systemctl restart bella-bot
  else
    warn "token do bot ainda nao informado: o bot sobe depois de  sudo $REPO_DIR/install/definir-token.sh"
  fi
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  curl -fs http://127.0.0.1:3007/health | grep -q '"ok":true' || die "servico de busca nao respondeu (journalctl -u bella-memory)"
  ! grep -q '^TELEGRAM_BOT_TOKEN=.' "$BELLA_HOME/.env" || systemctl is-active --quiet bella-bot || die "bot nao subiu (journalctl -u bella-bot)"
}
