-- Esquema generico da memoria da assistente. SEM dados. Idempotente.
-- Aplicar como superusuario do Postgres no banco da assistente:
--   sudo -u postgres psql -d <banco> -v ON_ERROR_STOP=1 -f schema.sql
CREATE EXTENSION IF NOT EXISTS vector;

-- Conversa com o dono (uma linha por mensagem). session_key = telegram:<ID_DONO>
CREATE TABLE IF NOT EXISTS conversation_history (
    id          serial PRIMARY KEY,
    session_key text NOT NULL,
    agent_id    text NOT NULL DEFAULT 'main',
    role        text NOT NULL,
    content     text NOT NULL,
    embedding   vector(384),
    tokens_used integer DEFAULT 0,
    created_at  timestamptz DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_conv_agent   ON conversation_history (agent_id);
CREATE INDEX IF NOT EXISTS idx_conv_created ON conversation_history (created_at DESC);
CREATE INDEX IF NOT EXISTS idx_conv_session ON conversation_history (session_key);
CREATE INDEX IF NOT EXISTS idx_conv_emb_hnsw ON conversation_history USING hnsw (embedding vector_cosine_ops);

-- Trechos de arquivos indexados (memoria, conhecimento, documentos do dono)
CREATE TABLE IF NOT EXISTS memory_chunks (
    id          serial PRIMARY KEY,
    source_file text NOT NULL,
    agent_id    text NOT NULL DEFAULT 'main',
    chunk_index integer NOT NULL DEFAULT 0,
    content     text NOT NULL,
    embedding   vector(384),
    file_hash   text,
    created_at  timestamptz DEFAULT now(),
    updated_at  timestamptz DEFAULT now(),
    UNIQUE (source_file, agent_id, chunk_index)
);
CREATE INDEX IF NOT EXISTS idx_chunks_agent  ON memory_chunks (agent_id);
CREATE INDEX IF NOT EXISTS idx_chunks_source ON memory_chunks (source_file);
CREATE INDEX IF NOT EXISTS idx_mchunks_emb_hnsw ON memory_chunks USING hnsw (embedding vector_cosine_ops);

-- Arquivos de mensagem ja consolidados (evita duplicar no cron de 5 min)
CREATE TABLE IF NOT EXISTS ingested_files (
    fname       text PRIMARY KEY,
    ingested_at timestamptz DEFAULT now()
);

-- Lembretes agendados (o cron dispara quando "quando" passa)
CREATE TABLE IF NOT EXISTS lembretes (
    id         serial PRIMARY KEY,
    quando     timestamptz NOT NULL,
    texto      text NOT NULL,
    chat_id    bigint,
    enviado    boolean DEFAULT false,
    created_at timestamptz DEFAULT now()
);

-- Promessas da assistente (toda frase "vou fazer X" entra aqui antes de sair)
CREATE TABLE IF NOT EXISTS promessas (
    id           serial PRIMARY KEY,
    criado_em    timestamptz NOT NULL DEFAULT now(),
    texto        text NOT NULL,
    dono         text NOT NULL DEFAULT 'assistente',
    evidencia    text,
    prazo        timestamptz,
    status       text NOT NULL DEFAULT 'aberta',
    agent_id     text,
    msg_id       text,
    fechado_em   timestamptz,
    nota         text,
    resposta     text,
    respondido_em timestamptz,
    CONSTRAINT promessas_status_check CHECK (status IN ('aberta','despachada','bloqueada','entregue','cancelada'))
);
CREATE INDEX IF NOT EXISTS promessas_abertas ON promessas (status, prazo) WHERE status IN ('aberta','despachada');

-- Registro de delegacao a subagentes (painel de quem faz o que)
CREATE TABLE IF NOT EXISTS agente_atividade (
    id                bigserial PRIMARY KEY,
    agente            text NOT NULL,
    tarefa            text NOT NULL,
    iniciado_em       timestamptz NOT NULL DEFAULT now(),
    terminado_em      timestamptz,
    status            text NOT NULL DEFAULT 'rodando',
    resultado         text,
    arquivos          text[],
    sessao            text,
    tokens            bigint,
    frente            text,
    agent_id          text,
    tokens_medidos    bigint,
    tokens_cache_read bigint
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_agente_atividade_agent_id ON agente_atividade (agent_id);
CREATE INDEX IF NOT EXISTS idx_agente_atividade_agente ON agente_atividade (agente, iniciado_em DESC);
CREATE INDEX IF NOT EXISTS idx_agente_atividade_status ON agente_atividade (status) WHERE status = 'rodando';

CREATE TABLE IF NOT EXISTS agente_atividade_passo (
    id           bigserial PRIMARY KEY,
    atividade_id bigint NOT NULL REFERENCES agente_atividade(id) ON DELETE CASCADE,
    texto        text NOT NULL,
    criado_em    timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS agente_atividade_passo_atividade_idx ON agente_atividade_passo (atividade_id, criado_em DESC);

-- Fila de tarefas longas (executadas por um servico separado, sobrevivem a reinicio da sessao)
CREATE TABLE IF NOT EXISTS tarefa_longa (
    id           bigserial PRIMARY KEY,
    descricao    text NOT NULL,
    prompt       text NOT NULL,
    status       text NOT NULL DEFAULT 'pendente',
    criado_em    timestamptz NOT NULL DEFAULT now(),
    iniciado_em  timestamptz,
    terminado_em timestamptz,
    resultado    text,
    pid          integer,
    tentativas   integer NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_tarefa_longa_status ON tarefa_longa (status) WHERE status IN ('pendente','rodando');
