# Criar o bot no Telegram, passo a passo

Você vai fazer duas coisas: **(A)** criar o bot (o "número de telefone" da sua assistente) e **(B)** descobrir o seu ID numérico, para que só você possa falar com ela. Leva uns 5 minutos.

> ⚠️ **O token do bot é uma senha.** Quem tiver o token controla o bot. Não envie por mensagem, e-mail, print, nem cole em conversa com IA. Você vai digitá-lo só no terminal do seu servidor (a tela não mostra o que você digita).

## A. Criar o bot

1. Abra o app do **Telegram** (celular ou computador).
2. Toque na **lupa** (busca) e digite `BotFather`. Escolha o resultado com o **selo azul de verificado**, chamado **BotFather** (o nome de usuário é `@BotFather`). Cuidado com imitações sem o selo.
3. Toque em **Iniciar** (ou envie `/start`). Ele responde com uma lista de comandos.
4. Envie o comando `/newbot`.
5. Ele pergunta o **nome** do bot. É o nome que aparece na conversa (pode ter espaço e acento). Exemplo: `Minha Assistente`. Envie.
6. Ele pergunta o **username**. Regras: só letras, números e `_`, precisa **terminar em `bot`** e ser único no mundo. Exemplos: `minha_assistente_bot`, `joana_assist_bot`. Se disser que já existe, tente outro.
7. Pronto: o BotFather responde "Done! Congratulations..." com uma linha parecida com:
   `Use this token to access the HTTP API:` seguida de um texto como `<NUMEROS>:AA<LETRAS_E_NUMEROS>` (numeros, dois pontos e uns 35 caracteres).
   Esse texto é o **token**. Toque nele para copiar (ou selecione e copie). **Não mostre a ninguém.**
8. (Opcional) Personalize com `/setuserpic` (foto), `/setdescription` e `/setabouttext`.
9. (Recomendado) Envie `/setprivacy`, escolha o seu bot e marque **Disable** se for usar em grupo. Para conversa privada nada é necessário.

Se o token vazar: no BotFather envie `/revoke`, escolha o bot, e um token novo é gerado (o antigo morre na hora).

## B. Descobrir o seu ID numérico do Telegram

O ID é um número (de 7 a 11 dígitos) que identifica **você**, diferente do `@usuario`.

**Opção 1: com um bot de ID (mais fácil).**
1. Na busca do Telegram, procure `@userinfobot` (ou `@myidbot`) e toque em **Iniciar**.
2. Ele responde com seus dados; o número em **Id** é o seu ID. Anote.

**Opção 2: pelo seu próprio bot (sem terceiros).**
1. No Telegram, abra **o seu bot** (busque pelo username que você criou) e toque em **Iniciar**; envie qualquer mensagem, como `oi`.
2. No navegador do computador, abra o endereço abaixo, trocando `SEU_TOKEN` pelo token (faça isto só no seu computador, em janela privada, e não compartilhe a tela):
   `https://api.telegram.org/botSEU_TOKEN/getUpdates`
3. Na resposta procure `"from":{"id":` seguido de um número: esse é o seu ID. (Se vier `"result":[]`, volte ao passo 1 e mande outra mensagem ao bot.)

## C. Falar com o bot pela primeira vez

1. Abra o seu bot no Telegram e toque em **Iniciar** (`/start`). **Isto é obrigatório:** um bot não pode puxar conversa com quem nunca falou com ele.
2. Ele ainda não responde (a instalação ainda vai ligar a assistente). Depois da instalação, qualquer mensagem sua recebe resposta.

## D. O que você leva para a instalação

| Dado | Exemplo | Onde digitar |
|---|---|---|
| Nome do bot / username | `Minha Assistente` / `minha_assistente_bot` | só para conferir |
| **Token** | `123456789:AA...` | no terminal do servidor (oculto) |
| Seu **ID numérico** | `123456789` | pergunta do instalador |
| Seu nome e o nome da assistente | `Joana` / `Bella` | pergunta do instalador |
