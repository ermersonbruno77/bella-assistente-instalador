# Etapa 5: ambiente Python, busca semantica (fastembed), voz (Whisper local + Piper) e Playwright
etapa_executar() {
  run_user python3 -m venv "$BELLA_HOME/venv"
  run_user "$BELLA_HOME/venv/bin/pip" install --quiet --upgrade pip wheel
  run_user "$BELLA_HOME/venv/bin/pip" install --quiet -r "$BELLA_HOME/bot/requirements.txt"
  # voz do Piper (modelo baixado do repositorio publico rhasspy/piper-voices); ajuste PIPER_VOICE para outro idioma
  local voice="${PIPER_VOICE:-pt_BR-faber-medium}"
  local lang="${voice%%-*}"; local lcode="${lang%%_*}"; local rest="${voice#*-}"; local name="${rest%-*}"; local qual="${rest##*-}"
  local base="https://huggingface.co/rhasspy/piper-voices/resolve/main/${lcode}/${lang}/${name}/${qual}/${voice}"
  for ext in onnx onnx.json; do
    [ -s "$BELLA_HOME/tts/${voice}.${ext}" ] || run_user curl -fsSL -o "$BELLA_HOME/tts/${voice}.${ext}" "${base}.${ext}"
  done
  # pre-carrega o modelo de embeddings (baixa uma vez, ~120 MB)
  run_user "$BELLA_HOME/venv/bin/python" -c "from fastembed import TextEmbedding; list(TextEmbedding('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2').embed(['teste']))"
  # navegador para tools/browser.py (opcional: INSTALAR_PLAYWRIGHT=0 pula)
  if [ "${INSTALAR_PLAYWRIGHT:-1}" = 1 ]; then
    run "$BELLA_HOME/venv/bin/pip" install --quiet playwright
    run "$BELLA_HOME/venv/bin/playwright" install --with-deps chromium
    run chown -R "$BELLA_USER":"$BELLA_USER" "$BELLA_HOME/venv"
  fi
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  "$BELLA_HOME/venv/bin/python" -c "import fastapi, psycopg2, fastembed, faster_whisper, piper" || die "dependencias Python incompletas"
  [ -s "$BELLA_HOME/tts/${PIPER_VOICE:-pt_BR-faber-medium}.onnx" ] || warn "voz do Piper nao baixada: resposta em audio cai para texto"
}
