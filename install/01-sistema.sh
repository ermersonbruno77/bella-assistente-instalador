# Etapa 1: pacotes do sistema
etapa_executar() {
  run apt-get update -y
  apt_install ca-certificates curl gnupg lsb-release software-properties-common git tmux ffmpeg jq rsync \
    build-essential python3 python3-venv python3-pip python3-dev libpq-dev poppler-utils tesseract-ocr \
    tesseract-ocr-por pandoc openssl cron sudo unzip gpg
  run timedatectl set-timezone "$TIMEZONE" || warn "nao consegui ajustar o fuso (segue em UTC; crons ficam em UTC)"
  run systemctl enable --now cron
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  for c in curl git tmux ffmpeg jq rsync python3 pdftotext tesseract openssl; do
    command -v "$c" >/dev/null || die "faltou o comando: $c"
  done
}
