# Etapa 7: unidades systemd e sudoers restrito
etapa_executar() {
  local u
  for u in bot memory agent tarefas vigia; do
    render "$REPO_DIR/systemd/bella-$u.service.tmpl" "/etc/systemd/system/${BELLA_SLUG}-$u.service" 644
  done
  render "$REPO_DIR/systemd/sudoers-bella.tmpl" "/etc/sudoers.d/${BELLA_SLUG}" 440
  [ "$DRY_RUN" = 1 ] || visudo -cf /etc/sudoers.d/${BELLA_SLUG} >/dev/null || { rm -f /etc/sudoers.d/${BELLA_SLUG}; die "sudoers invalido"; }
  run systemctl daemon-reload
  run systemctl enable ${BELLA_SLUG}-memory ${BELLA_SLUG}-bot ${BELLA_SLUG}-tarefas ${BELLA_SLUG}-agent ${BELLA_SLUG}-vigia
  # a sessao do Claude (bella-agent) so sobe na etapa 9, depois do login
  run systemctl restart ${BELLA_SLUG}-memory
  [ "$DRY_RUN" = 1 ] || for _ in $(seq 1 60); do curl -fs http://127.0.0.1:${MEM_PORT}/health >/dev/null && break; sleep 2; done
  run systemctl restart ${BELLA_SLUG}-tarefas
  if [ "$DRY_RUN" = 1 ] || grep -q '^TELEGRAM_BOT_TOKEN=.' "$BELLA_HOME/.env"; then
    [ "$DRY_RUN" = 1 ] || valida_token "$(grep '^TELEGRAM_BOT_TOKEN=' "$BELLA_HOME/.env" | cut -d= -f2-)" || die "o Telegram recusou o token (copiou inteiro? veja PASSO-A-PASSO-BOT-TELEGRAM.md)"
    run systemctl restart ${BELLA_SLUG}-bot
  else
    warn "token do bot ainda nao informado: o bot sobe depois de  sudo $REPO_DIR/install/definir-token.sh"
  fi
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  curl -fs http://127.0.0.1:${MEM_PORT}/health | grep -q '"ok":true' || die "servico de busca nao respondeu (journalctl -u ${BELLA_SLUG}-memory)"
  ! grep -q '^TELEGRAM_BOT_TOKEN=.' "$BELLA_HOME/.env" || systemctl is-active --quiet ${BELLA_SLUG}-bot || die "bot nao subiu (journalctl -u ${BELLA_SLUG}-bot)"
}
