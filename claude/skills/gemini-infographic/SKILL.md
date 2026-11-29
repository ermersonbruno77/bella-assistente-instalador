---
name: gemini-infographic
description: Gera o prompt de infográfico estilo lousa desenhada à mão para o Gemini, a partir de um conteúdo de origem (post, newsletter, artigo, notas). Use quando {{NOME_DONO}} pedir "infográfico de lousa", "infográfico no gemini", "gráfico desenhado à mão" ou "transforma isso em lousa".
---

# Infográfico no Gemini

Ao ser acionada, vá direto ao Passo 1, sem resumir o processo.

## Passo 1. Conteúdo de origem
Peça o conteúdo (post, trecho de newsletter, blog, nota ou tópicos soltos) e espere.

## Passo 2. Briefing
Em linguagem simples:
- Título (até 6 palavras, de impacto) e subtítulo opcional de uma linha.
- Estrutura central: passos, framework, comparação, números ou lista.
- Pontos-chave: 3 a 7, cada um com até 10 palavras.
- Sugestões visuais: setas, caixas, números destacados, ícones, cores de destaque, com posição e cor específicas. Se existir brand-kit.md, incorpore as cores.
- CTA de rodapé manuscrito: "Siga [Nome] [Bordão] pra mais conteúdo útil | Reposte ♻️".
Peça ajustes ou "gera". Espere a aprovação.

## Passo 3. Prompt final
Após aprovado, devolva em bloco de código, com o briefing no lugar do marcador:

```
Generate a single image of a physical, hand-drawn infographic on a large whiteboard or notebook page.

Crucial Style Instructions (Read First):
Medium: must look like a photograph of a real whiteboard or large paper notepad.
Texture: all elements look hand-made with colored marker pens (black, blue, red, green) and highlighters (yellow/orange). Lines slightly imperfect and wobbly, with ink texture.
No Digital Fonts: all text, headings and bullets appear handwritten in marker.

Layout: structure the 1080x1350 image as follows:

[INSIRA AQUI O BRIEFING: título, subtítulo, estrutura central, pontos-chave, sugestões visuais]

Use multi-colored markers for emphasis. Keep text large and legible. Slight imperfections everywhere. Make it look like a photograph of an actual notebook page.

Always include the handwritten text "Siga [Nome] [Bordão] pra mais conteúdo útil | Reposte ♻️" at the bottom, in the same hand-drawn marker style.
```

Instrução a {{NOME_DONO}}: colar numa conversa nova do Gemini com geração de imagem ligada, tamanho 1080x1350.

## Passo 4. Ajuste
Ofereça reescrever o prompt (menos cores, título maior, outro layout).

## Regras
- 1080x1350 é inegociável (vertical domina o feed).
- O CTA do rodapé sempre inclui ♻️ e a palavra "Reposte".
- Tópicos com menos de 10 palavras. Sempre esperar aprovação do briefing.
- Sem travessões. Português do Brasil, salvo se voice.md disser outro idioma.
