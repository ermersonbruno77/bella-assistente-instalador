---
name: estilo-de-edicao
description: Aprende o estilo de edição de vídeos de referência (3 a 5 links ou arquivos), salva como perfil reutilizável e depois edita qualquer vídeo bruto com esse perfil, mostrando o plano antes de cortar. Usar quando {{NOME_DONO}} pedir "aprende o estilo desses vídeos", "edita esse bruto no estilo X" ou "atualiza o estilo com o que eu corrigi". Nunca publica nada.
---

# Estilo de edição

Duas fases: **aprender** (referências viram um perfil salvo) e **editar** (bruto + perfil = vídeo pronto).
Pasta de trabalho: `workspace/edicao/{raw,refs,perfis,exports}`. O bruto nunca é alterado.

## Aprender
1. Receber 3 a 5 referências (arquivo ou link público; sem cookie de conta logada).
2. Medir cada uma com `ffprobe`/`ffmpeg`: duração, ritmo de corte (cortes por minuto), duração média de plano, formato (9:16/16:9), presença e estilo de legenda, loudness (`ffmpeg -af ebur128`), uso de música e efeitos.
3. Escrever o perfil em `perfis/<nome>.md` usando `perfis/_modelo.md`: ritmo, enquadramento, legenda (fonte, cor, posição, quantas palavras por vez), áudio, transições, abertura e fechamento.
4. Mostrar o perfil a {{NOME_DONO}} e perguntar o que ficou em dúvida. Só vira definitivo depois do OK.

## Editar
1. Ler o perfil inteiro. Se {{NOME_DONO}} não disse qual, usar o único existente e dizer qual.
2. Transcrever com Whisper local, achar pausas e erros medindo a onda do áudio, escolher a melhor tomada.
3. **Mostrar o plano** (cortes, legenda, áudio) antes de renderizar. Gerar 2 versões (A e B) quando ele não disse qual quer; iterar em trechos de 30 s antes do vídeo inteiro.
4. Renderizar com `ffmpeg` em `exports/`. Conferir o resultado: assistir quadros-chave, checar sincronia de legenda e nível de áudio.
5. Entregar o arquivo. Quando {{NOME_DONO}} pedir mudança, é sinal de que o perfil estava incompleto: atualizar o perfil.
