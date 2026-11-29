# Etapa 3: Node 22 (NodeSource) e Claude Code
etapa_executar() {
  if ! command -v node >/dev/null 2>&1 || [ "$(node -p 'process.versions.node.split(".")[0]' 2>/dev/null || echo 0)" -lt 22 ]; then
    run install -d -m 755 /etc/apt/keyrings
    if [ "$DRY_RUN" = 1 ]; then
      say "[dry-run] adicionaria o repositorio NodeSource (node_22.x) e instalaria nodejs"
    else
      curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor --yes -o /etc/apt/keyrings/nodesource.gpg
      echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_22.x nodistro main" > /etc/apt/sources.list.d/nodesource.list
      apt-get update -y
    fi
    apt_install nodejs
  fi
  run npm install -g @anthropic-ai/claude-code
  # Codex (OpenAI) e opcional, usado pelo modulo Maestro: so instala se INSTALAR_CODEX=1
  [ "${INSTALAR_CODEX:-0}" = 1 ] && run npm install -g @openai/codex || true
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  node --version | grep -q '^v22' || die "Node 22 nao instalado"
  command -v claude >/dev/null || die "Claude Code nao instalado"
  say "Claude Code: $(claude --version 2>/dev/null | head -1)"
}
