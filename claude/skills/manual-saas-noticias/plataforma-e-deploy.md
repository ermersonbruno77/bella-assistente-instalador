# Plataforma e deploy

## Stack recomendada
Backend Python (FastAPI) porque os SDKs de IA sao de primeira classe; PostgreSQL (JSONB, indices por conta, busca textual); fila Redis + workers (a API so enfileira; imagem leva de 10 a 40 s e nao pode rodar na requisicao); frontend Next.js (ou SPA leve); Nginx na frente; VPS unico no MVP (ex.: 4 vCPU, 8 GB) com docker-compose. Evitar serverless para os jobs longos de IA por causa de timeout e partida a frio.

## Modelo de dados (resumo)
`tenants`, `users`, `niche_configs`, `news_items` (com hash do titulo), `content_jobs`, `articles`, `carousels` + `carousel_cards`, `scripts`, `media_assets` (so a chave do objeto), `api_usage` (custo em centavos), `plans`. Tudo de negocio carrega `tenant_id`.

## Multi-tenant e seguranca
- Default deny: toda consulta filtra por `tenant_id`, que vem do token de login, nunca do corpo da requisicao.
- Seguranca em linha por conta no proprio banco (row level security) como garantia extra.
- Chaves de API so no servidor, via variaveis de ambiente do cofre; o navegador nunca fala com provedor de IA.
- Limite de requisicoes por conta e de geracoes por hora ligado ao plano.
- LGPD: guardar so dado publico de noticia; exclusao em cascata a partir da conta; trilha de auditoria.

## Midia e billing
Imagens em armazenamento de objetos compativel com S3, bucket privado, URL assinada e temporaria; rascunhos nao aprovados varridos apos ~30 dias, exportados mantidos ~90. Planos (gratis, inicial, profissional, agencia) por volume mensal de pecas e de nichos; consumo medido na tabela de uso.

## API e telas
Rotas REST para nichos, noticias, jobs, artigos, carrosseis, roteiros, exportacao. Telas: feed de noticias, editor de artigo, revisor de carrossel, teleprompter, fila do dia.

## Deploy
1. Servidor novo: usuario sem privilegio, chave SSH, firewall, Docker.
2. `docker-compose.yml` com api, worker, beat, postgres, redis, nginx; `.env.example` sem valores reais (copiar para `.env`, nunca versionar), incluindo tetos de gasto.
3. DNS e certificado HTTPS (ex.: `app.seudominio.com`, exemplo) com proxy reverso.
4. Crons: logica de produto no agendador da aplicacao (ingestao 2x ao dia, varredura social 1x de madrugada); infra no cron do servidor (limpeza de midia antiga diaria, backup diario do banco com retencao de 14 dias e copia externa).
5. Monitoramento: endpoint de saude, alertas de falha de job e de gasto acima do teto.
6. CI/CD simples: script de deploy que puxa o codigo, reconstroi e reinicia, com verificacao de saude no fim.
