# Etapa 9: login do Claude Code (interativo, feito por voce) e teste ponta a ponta
etapa_executar() {
  if [ "$DRY_RUN" = 1 ]; then
    say "[dry-run] pediria o login do Claude (OAuth), subiria bella-agent e faria o teste pelo Telegram"; return 0
  fi
  grep -q '^TELEGRAM_BOT_TOKEN=.' "$BELLA_HOME/.env" || die "falta o token do bot: rode  sudo $REPO_DIR/install/definir-token.sh  e depois  sudo ./install.sh --only 9"
  if ! sudo -u "$BELLA_USER" -H test -s "/home/$BELLA_USER/.claude/.credentials.json"; then
    cat <<MSG

O Claude Code precisa do SEU login (conta Claude Pro/Max). Isto e interativo e so voce faz:
  1. Rode:   sudo -iu $BELLA_USER claude
  2. Escolha o tema, depois "Login" / "Claude account with subscription".
  3. Abra o link no navegador, entre na sua conta, copie o codigo e cole no terminal.
  4. Quando aparecer o prompt, digite /exit.
Depois rode:  sudo ./install.sh --only 9
MSG
    [ "$ASSUME_YES" = 1 ] && die "login pendente (rode o passo acima e repita --only 9)"
    read -r -p "Ja fiz o login? [s/N] " r; [ "$r" = s ] || die "faca o login e rode novamente: sudo ./install.sh --only 9"
    sudo -u "$BELLA_USER" -H test -s "/home/$BELLA_USER/.claude/.credentials.json" || die "login nao encontrado"
  fi
  # sessao inicial: aceita confianca da pasta e comeca no CLAUDE.md
  systemctl restart ${BELLA_SLUG}-agent ${BELLA_SLUG}-vigia
  say "Aguardando a sessao subir (ate 90 s)..."
  for _ in $(seq 1 30); do sudo -u "$BELLA_USER" tmux has-session -t "$TMUX_SESSION" 2>/dev/null && break; sleep 3; done
  sleep 60
  # teste: a propria instalacao manda a primeira mensagem ao dono pelo outbox (prova bot + envio)
  sudo -u "$BELLA_USER" -H env BELLA_HOME="$BELLA_HOME" python3 -c "
import sys; sys.path.insert(0,'$BELLA_HOME/tools')
from bella_common import outbox_send
print(outbox_send('Instalacao concluida. Me mande qualquer mensagem aqui para testar a resposta.'))"
  sleep 6
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  ls "$BELLA_HOME"/bot/sent/sys-*.json >/dev/null 2>&1 || warn "a mensagem de teste ainda nao saiu (veja: tail $BELLA_HOME/bot/logs/bot.log)"
  systemctl is-active --quiet ${BELLA_SLUG}-agent || warn "bella-agent nao esta ativo (journalctl -u ${BELLA_SLUG}-agent)"
  say "Teste final, por voce: mande 'oi' ao seu bot no Telegram. A resposta deve chegar em ate 1 minuto."
}
