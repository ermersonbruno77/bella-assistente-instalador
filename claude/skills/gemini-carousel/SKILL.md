---
name: gemini-carousel
description: Gera um carrossel de slides 1080x1350 com identidade visual própria usando Gemini. Recebe o conteúdo, monta um briefing de design, espera a aprovação de {{NOME_DONO}} e então entrega um prompt de imagem por slide. Use quando pedirem "carrossel", "monta um carrossel", "transforma isso em carrossel" ou conteúdo de vários slides para redes sociais.
---

# Carrossel no Gemini

Ao ser acionada, vá direto ao Passo 1, sem resumir a skill.

## Passo 1. Reunir informações
Peça o conteúdo de origem (post, trecho de newsletter, notas, framework). Depois pergunte (AskUserQuestion):
- Estilo de marca: usar o brand-kit.md do projeto (se existir, usar exatamente seus hex e fontes), digitar cores, ou a assistente sugere.
- Quantidade de slides: 6, 8 (padrão) ou 10.

## Passo 2. Briefing de design
Slide a slide:
- Slide 1 (capa): gancho em texto grande e negrito, direção visual.
- Slides 2 a N-1 (corpo): uma ideia por slide.
- Slide N (CTA): pedido de compartilhamento, nome, link ou oferta.
Para cada slide: número, título (até 8 palavras), texto (até 15 palavras), sugestão visual (ícone, bloco de cor, ilustração, diagrama).
Peça ajustes ou "gerar". NÃO avance sem aprovação explícita.

## Passo 3. Prompts por slide
Depois de aprovado, um prompt por slide, cada um em seu bloco de código, numerados:

```
Atue como designer gráfico especialista. Crie um slide de carrossel para redes sociais com 1080x1350 pixels (proporção 4:5).

Estilo de marca:
- Cor primária: [HEX]
- Cor secundária: [HEX]
- Cor de destaque: [HEX]
- Tipografia: título industrial em negrito, corpo geométrico e limpo
- Estética: moderna, autoritária, alto contraste

Slide [N de M]: [objetivo do slide]
Conteúdo:
- Título: "[título]"
- Corpo: "[texto]"
- Elemento visual: [sugestão específica]

Layout:
- [posição e tamanho do título]
- [posição e tamanho do corpo]
- [posição do elemento visual]
- [tratamento do fundo]

Restrições:
- Proporção 4:5 em exatamente 1080x1350
- Sem marcas d'água nem logos, salvo indicado
- Manter consistência visual com os outros slides
```

Instrução a {{NOME_DONO}}: colar cada prompt em um chat novo do Gemini com criação de imagem ativada, um slide por vez, para controlar a consistência.

## Passo 4. Alternativa em um disparo
Ofereça um único prompt combinado para o carrossel inteiro (mais rápido, menos consistente).

## Regras
- Sempre travar na aprovação do briefing antes dos prompts de imagem.
- Só 1080x1350. Máximo de 15 palavras de corpo por slide.
- Estilo de marca idêntico em todos os prompts; capa e CTA visualmente distintos do corpo.
- Sem travessões.
