# Instruções para o AGENTE que vai instalar a Bella

> **Você é um agente de IA (Claude Code ou Codex)** e vai instalar a Bella para uma pessoa que **nunca fez isto antes**. Fale em português simples, sem jargão; quando usar um termo técnico, explique em uma frase. Faça **uma pergunta por vez**, espere a resposta e confirme o que entendeu. Seja paciente: a pessoa pode ter medo de "quebrar" alguma coisa. Diga sempre o que vai fazer ANTES de fazer e o resultado DEPOIS.

## Regras de ouro (leia duas vezes)

1. **Nunca peça, repita ou grave credencial em arquivo versionado nem em `/tmp`.** Credencial = senha do servidor, token do bot, chave de API, código de login. Elas ficam só em `$BELLA_HOME/.env` (permissão 600), dentro do servidor.
2. **O token do bot não passa pelo chat.** O caminho padrão é a própria pessoa digitá-lo, **oculto**, no terminal do servidor (script `install/definir-token.sh`). Se ela insistir em colar no chat, avise que ele passa a existir na conversa com a IA e que depois ela deve revogá-lo no BotFather (`/revoke`).
3. **O acesso ao servidor (SSH) é uma das perguntas.** A pessoa pode te passar a senha do servidor dela, que é dela e fica só nesta conversa, ou usar chave. Use a senha apenas em memória (variável de ambiente da sessão), nunca em arquivo, nunca em comando que apareça em listagem de processos, e nunca a repita. Veja "Parâmetro 1".
4. Antes de qualquer comando que altere o servidor, rode a versão `--dry-run` e mostre o resumo. Peça um "pode seguir?".
5. Depois de **cada** etapa, rode a verificação listada e só avance se passar. Se falhar, vá à seção "Problemas comuns" antes de tentar outra coisa. Não improvise soluções destrutivas (apagar banco, `rm -rf`, reinstalar o sistema) sem perguntar.
6. Não faça `git push`, não envie nada a ninguém, não abra portas no firewall além do SSH.

---

## 1. Parâmetros: pergunte um por vez

Explique cada um em linguagem leiga. Só estes são necessários; todo o resto é automático.

### Parâmetro 1: dados do servidor (VPS)
Pergunte:
- **O IP do servidor** ("o endereço numérico da máquina que você alugou; está no e-mail ou no painel da empresa de hospedagem").
- **O usuário SSH** ("o nome que você usa para entrar nela; normalmente `root` ou `ubuntu`").
- **Como ele(a) entra**: com **senha** ou com **chave**.

Pergunte: **"Como você quer me dar acesso ao servidor?"** Ofereça:

- **Opção 1, senha (a mais simples para quem nunca fez isto).** A pessoa informa a senha do servidor dela, aqui na conversa. Avise: "essa senha vai ficar nesta conversa; ao final da instalação, troque-a (eu te ensino) ou desative o acesso por senha". Para entrar: guarde a senha só em variável de ambiente (`export SSHPASS=...`), use `sshpass -e ssh -o StrictHostKeyChecking=accept-new USUARIO@IP` (instale `sshpass` se faltar). **Primeira ação no servidor:** gere uma chave SSH no computador dela, instale a chave pública no servidor (`ssh-copy-id`) e daí em diante use só a chave. Ao final, ofereça trocar a senha do servidor (`passwd`) e desativar login por senha.
- **Opção 2, você já está dentro do servidor.** A pessoa instalou o Claude Code ou o Codex no próprio servidor e roda este guia lá. Não há senha a passar e os comandos são locais.
- **Opção 3, chave SSH.** Se ela já usa chave: `ssh -o BatchMode=yes USUARIO@IP` (falha em vez de pedir senha, de propósito).

Confirme com: `ssh -o BatchMode=yes USUARIO@IP 'echo conectado; . /etc/os-release; echo $PRETTY_NAME; nproc; free -m | head -2'` (opções 1 e 3, via ssh) ou apenas `lsb_release -a; nproc; free -m` (opção 2). Esperado: Ubuntu 22.04, 2+ vCPU, ~8 GB. Se tiver menos de 6 GB de RAM, avise que a voz e a busca podem ficar lentas.

Se o usuário não for `root`, ele precisa de `sudo` (teste: `sudo -n true && echo ok`; se pedir senha, peça que a pessoa rode `sudo -v` no terminal dela antes).

### Parâmetro 2: o bot do Telegram
Explique: "O bot é o contato do Telegram pelo qual você vai falar com a sua assistente." Se a pessoa ainda não criou, entregue o arquivo **`PASSO-A-PASSO-BOT-TELEGRAM.md`** e espere. Pergunte o **nome** e o **username** do bot (só para conferir). **Não peça o token agora**: ele será digitado no passo 6 (veja a regra 2).

### Parâmetro 3: ID numérico do Telegram do dono
Explique: "É o número que identifica você no Telegram. O bot só vai obedecer a este número; ninguém mais consegue falar com ela." Ensine a descobrir (`PASSO-A-PASSO-BOT-TELEGRAM.md`, seção B). Confirme que são só dígitos (7 a 11).

### Parâmetro 4: nomes
- **Nome do dono** (como a assistente vai chamar a pessoa).
- **Nome da assistente** (sugestão: "Bella").
- (Se a pessoa quiser) idioma e fuso: padrões `pt-BR` e `America/Sao_Paulo`.

### Parâmetro 5: login do Claude Code (e, opcionalmente, Codex e Gemini)
Explique: "A inteligência da assistente é o Claude. Você vai entrar na sua conta Claude (plano Pro ou Max) pelo navegador, uma única vez. Eu não vejo sua senha."
- Isto é interativo e **só a pessoa faz** (etapa 9).
- Pergunte se quer ligar o **Codex** (OpenAI) e/ou o **Gemini** (Google) no módulo opcional **Maestro**. Se não souber, responda "dá para fazer depois" e siga sem.

### Resumo para confirmar (sem o token)
Mostre uma tabela com: IP, usuário, modo (A/B), nome do bot, ID do Telegram, nome do dono, nome da assistente, idioma, fuso. Peça "está tudo certo?".

---

## 2. Instalar

**Obter o código.** No servidor, como o usuário normal (não precisa ser root para clonar):
```bash
sudo apt-get update -y && sudo apt-get install -y git
git clone {{URL_DO_REPO}} bella-instalador && cd bella-instalador
```
Verificação: `ls install.sh install/ bot/ tools/ claude/ templates/` mostra tudo.

**Simulação** (nada é alterado). Exporte os parâmetros **não secretos** só na sessão (sem escrever em arquivo):
```bash
export OWNER_NAME="<nome do dono>" ASSISTANT_NAME="<nome da assistente>" OWNER_TELEGRAM_ID="<id>" LANGUAGE="pt-BR" TIMEZONE="America/Sao_Paulo"
sudo -E ./install.sh --dry-run --yes --token-depois
```
Mostre o resumo à pessoa. Deve terminar com "Instalação concluída (modo --dry-run)".

**Instalação de verdade, etapa por etapa.** Você pode rodar tudo com `sudo -E ./install.sh --yes --token-depois`, mas **para quem nunca fez isto, rode uma etapa por vez** (`--only N`), explique e verifique:

| Etapa | Comando | O que explicar | Verificação (deve passar) |
|---|---|---|---|
| 1 | `sudo -E ./install.sh --yes --token-depois --only 1` | "Instalo as ferramentas básicas do sistema." | `command -v tmux ffmpeg jq rsync pdftotext tesseract` lista caminhos |
| 2 | `--only 2` | "Crio um usuário só para a assistente, sem poderes de administrador, e as pastas." | `id bella` (ou o usuário escolhido) e `ls $BELLA_HOME/bot/bot.py` |
| 3 | `--only 3` | "Instalo o Node 22 e o Claude Code, o programa que é o cérebro." | `node --version` começa com `v22`; `claude --version` imprime versão |
| 4 | `--only 4` | "Instalo o banco de dados com busca por significado e crio as tabelas vazias." | `systemctl is-active postgresql` = active; `sudo -u postgres psql -d bella_memory -tA -c "SELECT extname FROM pg_extension WHERE extname='vector'"` = vector; 6 tabelas (o instalador confere) |
| 5 | `--only 5` | "Instalo o Python da assistente, os modelos de voz e de busca (baixa uns 500 MB; pode levar alguns minutos) e o navegador automático." | `$BELLA_HOME/venv/bin/python -c "import fastapi,psycopg2,fastembed,faster_whisper,piper"` sem erro; arquivo `.onnx` em `$BELLA_HOME/tts/` |
| 6 | `--only 6` | "Crio o arquivo de configurações (permissão restrita), o CLAUDE.md com o seu nome, a memória modelo, os agentes e as skills." | `stat -c %a $BELLA_HOME/.env` = 600; `grep -c '{{' $BELLA_HOME/CLAUDE.md` = 0; `ls $BELLA_HOME/.claude/agents` |
| (token) | **a pessoa roda no terminal dela:** `sudo ./install/definir-token.sh` | "Agora você cola o token do bot. A tela não mostra o que você digita; é normal." | o script diz "token gravado"; ele já valida no Telegram |
| 7 | `--only 7` | "Ligo os serviços que ficam sempre ativos." | `curl -s http://127.0.0.1:3007/health` retorna `"ok":true`; `systemctl is-active bella-bot bella-memory bella-tarefas` = active |
| 8 | `--only 8` | "Programo as rotinas automáticas." | `sudo crontab -u bella -l` mostra `consolidate-conversations` |
| 9 | `--only 9` | "Faço o login no Claude e o teste final." | veja abaixo |

> Se você rodou `--only` com as variáveis exportadas, mantenha o `sudo -E` (preserva as variáveis). O usuário do serviço e a pasta têm padrões `bella` para o usuário e uma pasta em `/opt/` com o mesmo nome; mude com `BELLA_SLUG`, `BELLA_HOME`, `BELLA_USER` se a pessoa pedir.


**Skills (opcionais).** A etapa 6 copia toda a pasta `claude/skills/` (39 skills; lista no `README.md`, seção "Skills incluídas"). Diga à pessoa que são opcionais e que ela pode apagar as que não quiser; as que usam serviço pago (videodb, reels-scripting, manual-saas-noticias) só funcionam com chave dela no `.env`. Verificação: `ls $BELLA_HOME/.claude/skills | wc -l` deve dar 39 (ou menos, se ela removeu alguma).

**Etapa 9, login do Claude (a pessoa faz; você guia):**
1. A pessoa roda no terminal: `sudo -iu bella claude`.
2. Escolha de tema (qualquer um) e depois **login com conta Claude (assinatura)**. Abre-se um link; ela o abre no navegador do **computador ou celular dela**, entra na conta, autoriza, copia o código e cola de volta no terminal.
3. Quando aparecer o campo de mensagem, ela digita `/exit`.
4. Você roda `sudo -E ./install.sh --yes --only 9`. O instalador sobe a sessão (`bella-agent`), o vigia e manda uma mensagem de teste ao Telegram da pessoa.

---

## 3. Teste de ponta a ponta (obrigatório)

1. Peça à pessoa: "Abra o seu bot no Telegram, toque em **Iniciar** e mande `oi`." (Sem o Iniciar o bot não consegue responder.)
2. Você confere nos bastidores, em ordem:
   - `tail -n 20 $BELLA_HOME/bot/logs/bot.log` mostra `msg recebida msg_id=...` e `assistente notificada`.
   - `ls $BELLA_HOME/bot/inbox/` tem um `.json` novo.
   - `sudo -u bella tmux capture-pane -t bella -p | tail -20` mostra a mensagem entrando no Claude Code.
   - Em até ~1 minuto: `ls $BELLA_HOME/bot/sent/` ganha um arquivo e a pessoa **recebe a resposta no Telegram**.
3. Teste de voz (se quiser): peça que ela mande um **áudio** curto. A primeira transcrição baixa o modelo Whisper (~500 MB) e demora; as seguintes são rápidas. Depois peça "responde em áudio": a resposta chega como mensagem de voz.
4. Teste de memória: `curl -sX POST http://127.0.0.1:3007/search -H 'Content-Type: application/json' -d '{"query":"oi","limit":3}'` (precisa de 5 min para o cron consolidar a conversa).
5. Só declare "instalado" quando a pessoa **confirmar que recebeu a resposta**.

**Primeira conversa:** sugira que a pessoa diga à assistente: "Vamos preencher o seu perfil." A assistente fará perguntas e preencherá `knowledge/user/USER.md` e `knowledge/soul/`.

---

## 4. Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `ssh: Permission denied` | usuário ou chave errados | confirme usuário; pessoa roda `ssh-copy-id`; a opção 2 evita o problema |
| `E: Could not get lock ... dpkg` | atualização automática rodando | espere 2 min e repita (`sudo systemctl status unattended-upgrades`) |
| Etapa 3: `claude: command not found` | PATH do npm global | `npm config get prefix`; use `/usr/bin/claude` ou `sudo npm i -g @anthropic-ai/claude-code` de novo |
| Etapa 4: `extension "vector" is not available` | pacote pgvector da versão errada | `sudo apt-get install -y postgresql-16-pgvector` e repita `--only 4` |
| Etapa 4: `FATAL: password authentication` mais tarde | `.env` regenerado com outra senha | não apague o `.env`; para recomeçar do zero, apague banco e `.env` juntos (pergunte antes) |
| Etapa 5 lenta ou "Killed" | pouca RAM | crie swap: `sudo fallocate -l 4G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile` e repita |
| Etapa 5: falha no `playwright install` | dependências do navegador | repita com `INSTALAR_PLAYWRIGHT=0` (a assistente funciona sem navegador); instale depois |
| `bella-bot` reinicia sem parar | token vazio ou inválido | `journalctl -u bella-bot -n 30`; rode `sudo ./install/definir-token.sh` |
| "O Telegram recusou o token" | token incompleto ou revogado | copie de novo, inteiro, do BotFather; veja se não tem espaço no fim |
| Bot não responde, mas `bot.log` mostra "descartado: usuário não autorizado" | ID errado | confira o ID (`PASSO-A-PASSO-BOT-TELEGRAM.md` B); ajuste `OWNER_TELEGRAM_ID` e `ALLOWED_USERS` no `.env`; `sudo systemctl restart bella-bot` |
| Bot não responde e `bot.log` nem mostra a mensagem | a pessoa não tocou em Iniciar, ou token de outro bot | peça `/start`; confira `getMe` |
| Mensagem chega em `inbox/` mas o Claude não reage | sessão tmux ausente ou parada no login | `sudo -u bella tmux ls`; `systemctl status bella-agent`; `tmux capture-pane -t bella -p`; refaça o login (etapa 9) |
| Tela do Claude parada em "trust this folder" | aviso de confiança | `sudo systemctl restart bella-agent` (o script atravessa o aviso); ou `sudo -u bella tmux attach -t bella` e confirme com Enter (saia com Ctrl+b, depois d) |
| "OAuth token expired" / "Please run /login" | login vencido | refaça o login da etapa 9 e `sudo systemctl restart bella-agent` |
| Resposta chega duplicada ou some | reescreveu o mesmo `<msg_id>.json` em < 15 min | use nome único por mensagem (está no `CLAUDE.md`) |
| Resposta em áudio vira texto | voz do Piper ausente | `ls $BELLA_HOME/tts/*.onnx`; repita `--only 5`; veja `bot.log` |
| Áudio recebido não é transcrito | modelo Whisper ainda baixando ou pouca RAM | espere o primeiro download; use `WHISPER_MODEL=base` no `.env` e reinicie o bot |
| `curl :3007/health` falha | serviço de busca ainda carregando o modelo (até 1 min) ou erro de banco | `journalctl -u bella-memory -n 30` |
| Disco enchendo | modelos e logs | `du -sh $BELLA_HOME/* | sort -h | tail`; limpe `bot/audio`, `bot/videos`, `backups` antigos |
| Cron não roda | usuário sem crontab | `sudo crontab -u bella -l`; repita `--only 8` |

Para qualquer erro novo: copie as últimas linhas do log relevante (**sem** tokens nem senhas: se aparecerem, apague-os do texto antes de mostrar), explique o que significam em português simples e proponha UMA correção por vez.

---

## 5. Encerramento

Entregue à pessoa, em poucas linhas:
- como falar com a assistente (Telegram) e como saber se ela está viva (`/status` no bot);
- onde ficam os arquivos (`$BELLA_HOME`) e que **memória, conhecimento e `.env` nunca são sobrescritos** ao atualizar;
- para copiar o backup diário para fora do servidor (`$BELLA_HOME/backups`);
- que, se o token ou a senha do banco vazarem, deve revogar o token no BotFather e trocar a senha do banco;
- o módulo opcional **Maestro** (`maestro/README.md`) e os **MCPs** opcionais (`docs/MCP-OPCIONAIS.md`) para depois.

Lembre-se: **nada de credencial em arquivo versionado nem em `/tmp`**. Se você criou algum arquivo temporário durante a instalação, apague-o e confirme.

## 6. Segunda instalação na MESMA VPS (outra pessoa, outro bot)

Cada instância é independente: usuário Linux, pasta, banco, serviços, porta de busca, bot do Telegram e login do Claude próprios. O que muda em relação ao fluxo normal:

1. **Antes de tudo, não mexa na instância que já existe.** Rode `systemctl list-units 'bella*' '*-bot.service' --no-pager`, `ls /opt` e `ss -tlnp | grep -E '300[0-9]'` para ver quais nomes e portas já estão em uso, e mostre à pessoa em linguagem simples.
2. Pergunte, um por vez, além dos parâmetros normais (nome, ID do Telegram, nome da assistente, token do bot **novo**, idioma, fuso):
   - **Apelido curto da instalação** (`BELLA_SLUG`): minúsculas, sem espaço, diferente de todos os já usados (ex.: `nay`). Ele vira o usuário Linux, a pasta `/opt/<apelido>`, o banco `<apelido>_memory` e o prefixo dos serviços (`<apelido>-bot`, `<apelido>-memory`...).
   - **Porta da busca** (`MEM_PORT`): a primeira instância usa 3007; use a próxima livre (3008, 3009...), conferida com `ss`.
   - Cada instância precisa de **um bot do Telegram próprio** (um token não pode ser usado em duas).
3. Exporte junto com os demais: `export BELLA_SLUG=<apelido> MEM_PORT=<porta>` e rode as etapas normalmente (`sudo -E ./install.sh --yes --token-depois --only N`). Pode pular a etapa 1 (pacotes do sistema já estão instalados) e use o **mesmo clone do repositório**.
4. Todas as verificações trocam `bella-` pelo apelido e `3007` pela porta escolhida (ex.: `curl -s http://127.0.0.1:3008/health`, `systemctl is-active <apelido>-bot`).
5. O login do Claude (etapa 9) é feito **com o usuário novo** (`sudo -u <apelido> -H claude`), numa conta Claude da própria pessoa.
6. Ao final, confirme que a instância antiga continua ativa (`systemctl is-active` dos serviços dela) e que o bot dela ainda responde. **Nunca** reinicie, edite ou apague nada da instância existente.

