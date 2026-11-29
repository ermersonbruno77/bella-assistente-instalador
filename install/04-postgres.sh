# Etapa 4: Postgres 16 + pgvector, banco, usuario e esquema (sem dados)
DB_NAME="${BELLA_SLUG}_memory"
etapa_executar() {
  if [ "$DRY_RUN" = 1 ]; then
    say "[dry-run] adicionaria o repositorio PGDG e instalaria postgresql-16 e postgresql-16-pgvector"
  elif ! command -v psql >/dev/null || ! dpkg -s postgresql-16 >/dev/null 2>&1; then
    install -d -m 755 /etc/apt/keyrings
    curl -fsSL https://www.postgresql.org/media/keys/ACCC4CF8.asc | gpg --dearmor --yes -o /etc/apt/keyrings/pgdg.gpg
    echo "deb [signed-by=/etc/apt/keyrings/pgdg.gpg] https://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list
    apt-get update -y
    DEBIAN_FRONTEND=noninteractive apt-get install -y postgresql-16 postgresql-16-pgvector
  fi
  run systemctl enable --now postgresql

  # senha do banco: gerada aqui, guardada so no .env do servidor (600)
  local envf="$BELLA_HOME/.env" pw=""
  if [ "$DRY_RUN" != 1 ] && [ -f "$envf" ] && grep -q '^DATABASE_URL=' "$envf"; then
    say "DATABASE_URL ja existe no .env: mantendo a senha atual (idempotente)"
    pw="$(grep '^DATABASE_URL=' "$envf" | sed -E 's#^DATABASE_URL=postgres(ql)?://[^:]+:([^@]+)@.*#\2#')"
  else
    pw="$(openssl rand -hex 24)"
  fi
  export DB_PASSWORD="$pw"
  if [ "$DRY_RUN" = 1 ]; then
    say "[dry-run] criaria o papel $BELLA_SLUG e o banco $DB_NAME e aplicaria database/schema.sql"
    return 0
  fi
  local dbuser="$BELLA_SLUG"
  sudo -u postgres psql -v ON_ERROR_STOP=1 -tA <<SQL
DO \$\$ BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname='$dbuser') THEN CREATE ROLE "$dbuser" LOGIN PASSWORD '$pw';
  ELSE ALTER ROLE "$dbuser" PASSWORD '$pw'; END IF;
END \$\$;
SQL
  sudo -u postgres psql -tA -c "SELECT 1 FROM pg_database WHERE datname='$DB_NAME'" | grep -q 1 \
    || sudo -u postgres createdb -O "$dbuser" "$DB_NAME"
  sudo -u postgres psql -v ON_ERROR_STOP=1 -d "$DB_NAME" -q -f "$REPO_DIR/database/schema.sql"
  sudo -u postgres psql -v ON_ERROR_STOP=1 -d "$DB_NAME" -q <<SQL
GRANT ALL ON ALL TABLES IN SCHEMA public TO "$dbuser";
GRANT ALL ON ALL SEQUENCES IN SCHEMA public TO "$dbuser";
SQL
  export DATABASE_URL="postgresql://$dbuser:$pw@127.0.0.1:5432/$DB_NAME"
  env_set DATABASE_URL
}
etapa_verificar() {
  [ "$DRY_RUN" = 1 ] && return 0
  psql "$DATABASE_URL" -tA -c "SELECT count(*) FROM information_schema.tables WHERE table_name IN ('conversation_history','memory_chunks','promessas','tarefa_longa','lembretes','agente_atividade')" | grep -q '^6$' \
    || die "tabelas nao criadas"
  psql "$DATABASE_URL" -tA -c "SELECT extname FROM pg_extension WHERE extname='vector'" | grep -q vector || die "pgvector ausente"
}
