# Funcoes comuns do instalador. Carregado por install.sh (nao executar direto).

say()    { printf '%s\n' "$*"; }
ok()     { printf '\033[32m[ok]\033[0m %s\n' "$*"; }
warn()   { printf '\033[33m[aviso]\033[0m %s\n' "$*" >&2; }
die()    { printf '\033[31m[erro]\033[0m %s\n' "$*" >&2; exit 1; }
titulo() { printf '\n\033[1m== %s ==\033[0m\n' "$*"; }

# run: executa o comando, ou so imprime em --dry-run
run() {
  if [ "${DRY_RUN:-0}" = 1 ]; then printf '[dry-run] %s\n' "$*"; return 0; fi
  "$@"
}
# run_user: executa como o usuario do servico
run_user() {
  if [ "${DRY_RUN:-0}" = 1 ]; then printf '[dry-run] (como %s) %s\n' "$BELLA_USER" "$*"; return 0; fi
  sudo -u "$BELLA_USER" -H env BELLA_HOME="$BELLA_HOME" "$@"
}
# write_file <destino> <modo> : le o conteudo do stdin
write_file() {
  local dest="$1" mode="$2"
  if [ "${DRY_RUN:-0}" = 1 ]; then printf '[dry-run] gravaria %s (modo %s)\n' "$dest" "$mode"; cat >/dev/null; return 0; fi
  install -d -m 755 "$(dirname "$dest")"
  umask 077; cat > "$dest.tmp"; chmod "$mode" "$dest.tmp"; mv "$dest.tmp" "$dest"
}

require_root() { [ "$(id -u)" -eq 0 ] || die "rode com sudo (precisa instalar pacotes e criar servicos)"; }

check_ubuntu() {
  . /etc/os-release 2>/dev/null || die "sistema sem /etc/os-release"
  if [ "${ID:-}" != "ubuntu" ] || [ "${VERSION_ID:-}" != "22.04" ]; then
    warn "testado em Ubuntu 22.04; este e ${PRETTY_NAME:-desconhecido}"
    [ "${DRY_RUN:-0}" = 1 ] || [ "${ASSUME_YES:-0}" = 1 ] || { read -r -p "Continuar mesmo assim? [s/N] " r; [ "$r" = s ] || exit 1; }
  fi
  local mem; mem=$(awk '/MemTotal/ {print int($2/1024)}' /proc/meminfo)
  [ "$mem" -ge 6500 ] || warn "memoria ${mem} MB: recomendado 8 GB (voz e busca semantica pesam)"
}

# pergunta <VAR> <texto> [padrao] [secreto=0]
pergunta() {
  local var="$1" txt="$2" def="${3:-}" secret="${4:-0}" val="${!1:-}"
  if [ -z "$val" ]; then
    if [ "${DRY_RUN:-0}" = 1 ] || [ "${ASSUME_YES:-0}" = 1 ]; then
      val="$def"; [ -n "$val" ] || { [ "${DRY_RUN:-0}" = 1 ] && val="<${var}>" || die "falta $var (defina a variavel de ambiente)"; }
    elif [ "$secret" = 1 ]; then
      read -r -s -p "$txt: " val; echo
    else
      read -r -p "$txt${def:+ [$def]}: " val; val="${val:-$def}"
    fi
  fi
  [ -n "$val" ] || die "$var nao pode ficar vazio"
  printf -v "$var" '%s' "$val"; export "${var?}"
}

coleta_parametros() {
  titulo "Parametros"
  say "Vou pedir so o que nao da para descobrir sozinho. Nada disto vai para o repositorio:"
  say "tudo fica em arquivo com permissao 600 no seu servidor."
  pergunta OWNER_NAME "Seu nome (como a assistente deve te chamar)"
  pergunta ASSISTANT_NAME "Nome da sua assistente (ex.: Bella)" "Bella"
  pergunta OWNER_TELEGRAM_ID "Seu ID numerico do Telegram (veja PASSO-A-PASSO-BOT-TELEGRAM.md)"
  [[ "$OWNER_TELEGRAM_ID" =~ ^[0-9]{5,15}$ || "$DRY_RUN" = 1 ]] || die "ID do Telegram deve ser so numeros"
  if [ "${TOKEN_DEPOIS:-0}" != 1 ]; then
    pergunta TELEGRAM_BOT_TOKEN "Token do bot (do BotFather; nao aparece enquanto voce digita)" "" 1
  fi
  export TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN:-}"
  pergunta LANGUAGE "Idioma da assistente" "pt-BR"
  pergunta TIMEZONE "Fuso horario" "America/Sao_Paulo"
  export BELLA_SLUG="${BELLA_SLUG:-bella}"
  export BELLA_HOME="${BELLA_HOME:-/opt/${BELLA_SLUG}}"
  export BELLA_USER="${BELLA_USER:-${BELLA_SLUG}}"
  export TMUX_SESSION="${TMUX_SESSION:-${BELLA_SLUG}}"
  export MEM_PORT="${MEM_PORT:-3007}"
  say "Pasta de instalacao: $BELLA_HOME   Usuario do servico: $BELLA_USER"
}

# render <origem> <destino> <modo>: troca {{CHAVES}} e @CHAVES@ pelas variaveis do ambiente
render() {
  local src="$1" dest="$2" mode="${3:-644}"
  if [ "${DRY_RUN:-0}" = 1 ]; then printf '[dry-run] renderizaria %s -> %s\n' "${src#$REPO_DIR/}" "$dest"; return 0; fi
  install -d -m 755 "$(dirname "$dest")"
  python3 "$REPO_DIR/install/render.py" "$src" > "$dest.tmp"
  chmod "$mode" "$dest.tmp"; mv "$dest.tmp" "$dest"
  chown "$BELLA_USER":"$BELLA_USER" "$dest" 2>/dev/null || true
}

apt_install() {
  run env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends "$@"
}

# env_set CHAVE...: grava no .env do servidor (600) os valores das variaveis de mesmo nome
env_set() {
  if [ "${DRY_RUN:-0}" = 1 ]; then printf '[dry-run] gravaria no .env: %s\n' "$*"; return 0; fi
  BELLA_HOME="$BELLA_HOME" python3 "$REPO_DIR/install/envset.py" "$@"
  chown "$BELLA_USER":"$BELLA_USER" "$BELLA_HOME/.env" 2>/dev/null || true
}

# carrega_env_existente: permite retomar com --only/--from sem perder a senha do banco
carrega_env_existente() {
  [ -f "$BELLA_HOME/.env" ] || return 0
  local l
  l="$(grep -m1 '^DATABASE_URL=' "$BELLA_HOME/.env" 2>/dev/null || true)"
  [ -z "$l" ] || export DATABASE_URL="${l#DATABASE_URL=}"
}

# valida_token: confere o token no Telegram SEM colocar o valor na linha de comando (nao aparece em ps)
valida_token() {
  local t="${1:-}"
  [ -n "$t" ] || return 1
  printf 'url = "https://api.telegram.org/bot%s/getMe"\n' "$t" | curl -s -m 15 -K - | grep -q '"ok":true'
}
