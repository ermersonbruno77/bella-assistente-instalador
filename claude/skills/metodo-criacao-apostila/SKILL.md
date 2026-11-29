---
name: metodo-criacao-apostila
description: Transforma uma aula gravada (video ou audio) em apostila HTML navegavel de arquivo unico, com indice lateral de capitulos, tema escuro, navegacao por teclado e tipografia confortavel. Use quando {{NOME_DONO}} pedir para materializar uma aula, live ou treinamento como material de estudo.
---

# Apostila a partir de uma aula gravada

Tarefa operacional: {{NOME_ASSISTENTE}} executa (ou delega), valida e entrega o link ou arquivo para {{NOME_DONO}}.

## Quando usar
- Aulas, lives ou treinamentos precisam virar material de estudo indexavel.
- Nao se quer depender de plataforma de ensino fechada nem de PDF travado.
- Quer versionar o material em Git.

## Entregaveis
- Um unico `index.html` (sem build, sem framework).
- Indice lateral clicavel, scroll com destaque do capitulo atual, botoes Anterior/Proximo, setas do teclado.
- Tema escuro, responsivo, menu lateral em gaveta no celular.
- Cada capitulo com ancora propria (`#cap-1`, `#cap-2`...).

## Pipeline (7 etapas)
1. **Audio**: `ffmpeg -i aula.mp4 -vn -ar 16000 -ac 1 aula.mp3` (16 kHz mono e o ideal para transcricao).
2. **Transcricao**: Whisper local (`whisper aula.mp3 --language pt --model medium --output_format txt`). Modelos `tiny/base` tem qualidade ruim em portugues; `medium` e o padrao recomendado; `large-v3` e o melhor e o mais lento.
3. **Limpeza**: tirar muletas, repeticoes e autocorrecoes, preservando todo conteudo tecnico, exemplos e a voz em primeira pessoa. Devolver so o texto limpo.
4. **Segmentacao**: pedir ao modelo de linguagem de 8 a 15 capitulos, cada um com titulo descritivo (5 a 9 palavras), frase de inicio citada do texto e resumo de uma frase. Salvar em `chapters.json`.
5. **Enriquecimento por capitulo**: reescrever em prosa fluida, mantendo o tom didatico; intro de 2 a 3 frases; exemplos praticos quando natural; paragrafo de fechamento; listas, comandos e codigo em markdown. Juntar tudo em `apostila.md`.
6. **Template HTML**: barra lateral fixa (indice), area central de leitura (largura ate ~880 px, linha ~1.7), blocos de codigo, botoes de navegacao, `IntersectionObserver` para marcar o capitulo ativo, listener de teclado (setas/PageUp/PageDown), gaveta mobile abaixo de 768 px. O markdown vai embutido em uma constante JS e convertido por um conversor minimo (titulos, codigo, negrito, listas, paragrafos); cada `## ` vira um capitulo.
7. **Injecao e publicacao**: substituir o marcador de conteudo no template (escapando crases, barras invertidas e `${`), conferir abrindo o arquivo, publicar em qualquer hospedagem estatica.

Paleta sugerida (exemplo): fundo `#0a0a0a`, texto `#e5e5e5`, destaque `#00ff88`, bordas `#1f1f1f`; fonte de texto sem serifa e fonte monoespacada para titulos e codigo.

## Boas praticas
- Numerar capitulos no titulo; manter cada um entre 800 e 2000 palavras.
- Terminar com um capitulo "Resumo" em topicos.
- Um exemplo pratico para cada conceito teorico.
- Antes de publicar, procurar por nomes ou dados sensiveis ditos em aula.

## Variacoes
Player de audio no topo; video incorporado; quiz de 3 perguntas ao fim de cada capitulo; PDF para download (`wkhtmltopdf index.html apostila.pdf`).

## Erros comuns
| Erro | Causa | Solucao |
|---|---|---|
| Transcricao trava em video longo | modelo grande sem GPU | modelo menor ou `--device cuda` |
| HTML quebra ao injetar | crases dentro de blocos de codigo | escapar antes de injetar |
| Indice nao acompanha o scroll | `IntersectionObserver` indisponivel | simplificar ou usar polyfill |
| Gaveta mobile nao abre | `transform` em pai com `overflow:hidden` | revisar o CSS do pai |

Tempo total: 30 a 90 minutos por aula.
