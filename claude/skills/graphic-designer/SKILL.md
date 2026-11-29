---
name: graphic-designer
description: Cria artes para posts do LinkedIn, decidindo entre uma arte estruturada em HTML/CSS e um infográfico gerado por IA conforme o conteúdo do post. Use quando {{NOME_DONO}} pedir "cria uma arte", "faz um visual", "arte pro meu post", "imagem pro LinkedIn", ou terminar um post e quiser uma arte combinando.
---

# Designer de Artes

Ao ser acionada, vá direto ao Passo 1, sem resumir nem explicar opções.

## Passo 1. Ler o post
Procure o post mais recente no projeto; senão peça para colar. Depois pergunte (AskUserQuestion) o tipo de arte:
- Arte HTML/CSS: layout limpo e editável (framework, comparação, passos, dados); exporta por print.
- Infográfico de quadro branco: desenhado à mão com marcador, gerado no Gemini.
- Infográfico de marca: profissional, nas cores de marca, gerado no Gemini.
- Você decide: se o post tem passos numerados, frameworks, comparações ou dados, Caminho A; se resume fluxo, dicas, conceito ou história, Caminho B.

## Caminho A. HTML/CSS
- 1200 x 1400 px; fundo escuro (#1a1a2e ou cor de marca), texto claro de alto contraste.
- Fonte sans-serif limpa (Inter, system-ui); uma cor de destaque; padding mínimo de 40px; sem imagens de banco.
- O conteúdo define o número de blocos (3 passos = 3 blocos). O limite é a legibilidade no celular.
- Um único arquivo HTML com CSS inline e meta viewport.
- Destile o post: título curto (5 a 8 palavras), pontos-chave em blocos visuais (ícones Unicode liberados), rodapé com o nome do autor (de about-me.md, se houver).
- Salve o HTML e oriente: abrir no navegador e tirar print.

## Caminho B. Prompt de imagem
Extraia do post: título/gancho (5 a 10 palavras), 3 a 6 pontos curtos, números ou dados relevantes, linha de rodapé (autor e CTA).

Estilo 1, quadro branco (sempre cara de marcador imperfeito, textura de caderno):
```
Gere uma única imagem de um infográfico físico, desenhado à mão, num quadro branco grande ou folha de caderno.
Meio: deve parecer fotografia de um quadro branco ou bloco de papel real.
Textura: canetas marcadoras (preta, azul, vermelha, verde) e marca-textos (amarelo/laranja); linhas levemente trêmulas, com textura de tinta.
Sem fontes digitais: todo texto manuscrito em marcador.
Layout 1080x1350:
TÍTULO (grande, em negrito, no topo): [título]
CONTEÚDO: [3 a 6 pontos, cada um uma linha curta manuscrita com número ou ícone pequeno]
[Números ou estatísticas grandes, circulados ou em caixa]
Marcadores de várias cores para ênfase, texto grande e legível, pequenas imperfeições.
Inclua na base o texto manuscrito "[Nome do autor] | Repost".
```

Estilo 2, marca (peça as cores se não souber; veja about-me.md/brand-kit.md):
```
Gere uma imagem de infográfico profissional em 1080x1350 pixels.
Estilo: limpo, moderno, editorial, design flat, cantos retos, tipografia forte. Sem 3D, sem gradientes, sem banco de imagens.
Cores: fundo [cor primária ou neutro escuro]; texto [alto contraste]; destaque [cor secundária].
TÍTULO (topo, grande, negrito): [título]
CORPO: [3 a 6 pontos curtos, cada um com círculo numerado, check ou ícone simples]
[Estatísticas como números grandes com rótulo]
RODAPÉ: [Nome do autor] | [CTA]
Texto grande e fácil de escanear, no máximo 40 palavras na imagem toda. Sem bordas decorativas, marcas d'água ou logos.
```
Mostre o prompt completo em bloco de código; ele deve funcionar sozinho no Gemini.

## Depois de qualquer caminho
Sugira avaliar o post antes de publicar.

## Regras
- Leia o post antes de desenhar; a arte resume o conteúdo, não ilustra conceito abstrato.
- Destile o conteúdo; nunca copie o post inteiro.
- Sem travessões. Português do Brasil.
