# Bella: assistente pessoal 24 h com Claude Code

A Bella é um assistente pessoal que roda num servidor seu (VPS) o dia inteiro e conversa com você pelo **Telegram**, por texto ou áudio. Por trás dela está o **Claude Code** (da Anthropic) com:

- **memória que não esquece**: cada conversa vai para um banco Postgres com busca por significado (pgvector);
- **um time de agentes** especializados (programação, QA, segurança, copy, inglês, nutrição, finanças pessoais, LinkedIn, marketing...);
- **ferramentas**: busca na web, navegador automatizado, leitura de PDF/imagem/vídeo, lembretes, registro de promessas, fila de tarefas longas;
- **rotinas** (cron) que consolidam a memória, fazem backup e vigiam a saúde dos serviços.

Tudo roda no **seu** servidor, com a **sua** conta Claude. Nada deste repositório contém senha, token, chave ou dado pessoal: os segredos são gerados ou digitados por você durante a instalação e ficam só no servidor, em arquivo com permissão 600.

> Este projeto não é afiliado à Anthropic, à OpenAI nem ao Google. Você precisa de uma conta Claude com plano que permita o Claude Code (Pro ou Max).

## Arquitetura

```
 Você (Telegram)                           SERVIDOR (Ubuntu 22.04)
 ┌──────────────┐   mensagem/áudio   ┌────────────────────────────────────────────────────┐
 │  app Telegram│ ─────────────────▶ │ bella-bot (Python, systemd)                        │
 │              │                    │   ├─ transcreve áudio (faster-whisper, local)      │
 │              │ ◀───────────────── │   ├─ grava em bot/inbox/*.json                     │
 └──────────────┘   texto/voz/arquivo│   └─ injeta o texto na sessão tmux ───────┐        │
                                     │                                            ▼        │
                                     │ bella-agent: tmux ▶ Claude Code (CLAUDE.md, agentes, skills)
                                     │      │  escreve resposta em bot/outbox/*.json        │
                                     │      │  (bot envia; voz = Piper local)               │
                                     │      ├─▶ tools/ (web, browser, ingest, promessas,    │
                                     │      │          tarefa_longa, agente_log, lembretes) │
                                     │      └─▶ memória: memory/*.md + Postgres 16/pgvector │
                                     │              ▲                                        │
                                     │ bella-memory (FastAPI :3007, fastembed 384 dim)       │
                                     │ bella-tarefas (fila de tarefas longas, cgroup próprio)│
                                     │ bella-vigia (segundo plano + reinício por contexto)   │
                                     │ cron: consolida conversa (5 min), healthcheck,        │
                                     │       lembretes, promessas, backup, monitores         │
                                     └────────────────────────────────────────────────────┘
```

O bot é um processo **separado** do Claude: se o Claude reiniciar, nenhuma mensagem se perde (ficam na fila `inbox/`).

## Requisitos

| Item | Mínimo |
|---|---|
| Servidor | VPS Ubuntu **22.04**, 2 vCPU, **8 GB RAM**, 40 GB de disco, acesso root/sudo |
| Conta Claude | Pro ou Max (login feito por você, no navegador) |
| Telegram | uma conta sua e um bot criado no BotFather (veja `PASSO-A-PASSO-BOT-TELEGRAM.md`) |
| Opcionais | contas Codex (OpenAI) e Gemini (Google) para o módulo Maestro; chaves de voz (Gemini/ElevenLabs) |

## Ordem de instalação

1. Crie o bot e descubra seu ID: `PASSO-A-PASSO-BOT-TELEGRAM.md`.
2. Entre no servidor e clone este repositório (`git clone https://github.com/ermersonbruno77/bella-assistente-instalador.git && cd` na pasta).
3. Rode `sudo ./install.sh --dry-run` para ver o que será feito, depois `sudo ./install.sh`.
   As etapas são numeradas e idempotentes (pode repetir ou retomar com `--from N`):

| # | Etapa | O que faz |
|---|---|---|
| 1 | sistema | pacotes (tmux, ffmpeg, poppler, tesseract, pandoc, build) |
| 2 | usuário e pastas | usuário do serviço (sem sudo amplo), cópia das ferramentas |
| 3 | Node 22 + Claude Code | NodeSource, `npm i -g @anthropic-ai/claude-code` |
| 4 | Postgres 16 + pgvector | banco, papel com senha aleatória, esquema sem dados |
| 5 | Python | venv, fastembed, faster-whisper, Piper (voz), Playwright |
| 6 | configuração | `.env` (600), `CLAUDE.md`, memória modelo, agentes, skills, hooks |
| 7 | serviços | systemd (bot, busca, tarefas, vigia, sessão) + sudoers restrito |
| 8 | cron | rotinas de referência |
| 9 | login e teste | login do Claude (interativo, seu) e teste pelo Telegram |

4. Mande "oi" ao seu bot. A primeira resposta pode levar até 1 minuto.

**Instalar com ajuda de uma IA:** abra `INSTALAR-COM-IA.md`; ele foi escrito para um agente (Claude Code ou Codex) conduzir a instalação com você, passo a passo, sem você precisar entender de servidor.

## O que há na pasta

```
install.sh, install/        instalador em etapas (--dry-run, --only, --from)
bot/                        bot Telegram, serviço de busca semântica, consolidação, healthcheck
database/schema.sql         esquema do banco (sem dados)
tools/                      ferramentas e hooks do Claude Code
maestro/                    módulo opcional (divide trabalho entre Claude, Codex e Gemini)
claude/agents, claude/skills   time de agentes e skills genéricos (com {{placeholders}})
templates/                  CLAUDE.md, memória e "alma" (SOUL, USER, IDENTITY, LESSONS) a preencher
systemd/, cron/             unidades e crontab de referência (templates)
docs/MCP-OPCIONAIS.md       como ligar Meta Ads, Hotmart e Vercel (opcional)
.env.example                nomes das variáveis (valores vazios)
```

## Skills incluídas (39, todas opcionais)

As skills ficam em `claude/skills/` e são copiadas inteiras para `$BELLA_HOME/.claude/skills/` na etapa 6. **Todas são opcionais**: a assistente funciona sem elas, e você pode apagar a pasta de qualquer uma em `claude/skills/` antes de instalar (ou em `.claude/skills/` depois). Algumas dependem de serviço de terceiros com chave **sua**, que fica vazia no `.env` (videodb, reels-scripting, manual-saas-noticias).

Já existentes: humanizer, hook-generator, carrossel, landing-pages, criar-subagente, find-skills, retencao (ampliada com o catálogo de retenção), estilo-de-edicao, codigo-3-fases.

Adicionadas:

| Skill | Para que serve |
|---|---|
| `analytics-dashboard` | Dashboard e análise do LinkedIn Analytics |
| `content-matrix` | Matriz de ideias de post (pilares x formatos) |
| `gemini-carousel` | Carrossel com briefing aprovado e prompts por slide |
| `gemini-infographic` | Infográfico estilo lousa (prompt de imagem) |
| `graphic-designer` | Arte para post (HTML/CSS ou infográfico por IA) |
| `impeccable` | Processo de design e revisão de interface (resumo do método) |
| `marketing-completo` | Marketing de resposta direta: oferta, copy, funil, Meta Ads, métricas |
| `newsletter-voice` | Instruções de escrita de newsletter na voz do dono |
| `niche-research` | Pesquisa das histórias da semana de um nicho |
| `pinned-comment` | Comentário fixado + prompt de imagem |
| `post-formatter` | Post com framework (PAS, AIDA, BAB, STAR, SLAY) |
| `post-scorer` | Nota de um rascunho de post contra dados de desempenho |
| `post-writer` | Post na voz do dono |
| `profile-optimizer` | Otimização de perfil profissional |
| `quote-post` | Post de citação |
| `reels-scripting` | Roteiro de Reels |
| `remotion-best-practices` | Boas práticas para vídeo em React (Remotion), resumo |
| `videodb` | Vídeo por API (VideoDB); exige chave própria |
| `viral-roteiro` | Descobrir, analisar e adaptar vídeos virais |
| `voice-builder` | Entrevista que gera about-me.md e voice.md |
| `youtube-thumbnail` | Miniatura de YouTube |
| `metodo-criacao-apostila` | Aula gravada vira apostila HTML (resumo do método) |
| `metodo-analise-bmad-instagram` | Análise de perfil e plano de 30 dias (resumo do método) |
| `metodo-criacao-propostas` | Call de venda vira site de proposta (resumo do método) |
| `metodo-plano-negocios-aluno` | Plano de negócios por etapas (resumo do método) |
| `metodo-trafego-meta-ads` | Tráfego pago pelo MCP oficial da Meta (só metodologia) |
| `manual-saas-noticias` | Fábrica de conteúdo a partir de notícias (resumo do método) |
| `landing-funil` | Design system de páginas de funil (editorial, claro e escuro) |
| `landing-neobrutalista` | Design system neo-brutalista (tokens e componentes) |
| `curriculo-vaga` | Currículo sob medida e checagem para triagem automática (ATS) |

## Depois de instalar

- Converse com ela e **preencha** `knowledge/user/USER.md` e `knowledge/soul/*.md` (ela mesma pode fazer isso perguntando a você).
- Ajuste ou crie agentes em `$BELLA_HOME/.claude/agents/` (skill `criar-subagente`).
- Logs: `journalctl -u bella-bot -f`, `tail -f $BELLA_HOME/bot/logs/bot.log`.
- Backup: roda diariamente em `$BELLA_HOME/backups`; **copie para fora do servidor** (rsync/rclone) e, se quiser cifrar, defina `BACKUP_PASSPHRASE_FILE` no `.env`.
- Atualizar: `git pull && sudo ./install.sh --only 2,6` (nunca sobrescreve memória, conhecimento nem `.env`).

## Segurança em uma página

- O bot só aceita mensagens do ID do Telegram do dono.
- O token do bot e a senha do banco ficam só em `$BELLA_HOME/.env` (600). Não os cole em conversas nem em arquivos do repositório. Se vazar, revogue no BotFather (`/revoke`).
- A sessão do Claude roda com `--dangerously-skip-permissions` (necessário para operar sozinha) sob um **usuário sem sudo amplo**; o único sudo liberado é reiniciar as unidades da Bella.
- Porta 3007 (busca) escuta só em `127.0.0.1`. Mantenha o firewall fechado, salvo SSH.
- Ações externas (enviar mensagem, publicar, gastar) exigem aprovação sua: está no `CLAUDE.md`.

## Licença

Escolha a licença do seu repositório. A skill `humanizer` mantém a licença MIT original (arquivo `LICENSE` junto dela).
