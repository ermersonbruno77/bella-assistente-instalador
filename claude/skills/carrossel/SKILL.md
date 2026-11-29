---
name: carrossel
description: Ciclo completo de carrossel para Instagram/LinkedIn (1080x1350): ideia, roteiro slide a slide, arte, legenda e checagem. Usar quando {{NOME_DONO}} pedir "faz um carrossel sobre X", "transforma isso em carrossel" ou "pesquisa essa notícia e monta um carrossel". Nunca publica sem aprovação.
---

# Carrossel

## Fluxo
1. **Fonte e objetivo.** Qual é o assunto, para quem e qual ação o leitor deve tomar no último slide. Se o assunto for notícia ou dado, buscar a fonte primária (ferramenta `web.py`) e anotar o link. Dado factual sem fonte não entra na arte.
2. **Roteiro** (7 a 10 slides): slide 1 gancho (use a skill `hook-generator`), slides do meio uma ideia por slide com frase curta (máx. 25 palavras), penúltimo prova ou exemplo, último chamada para ação. Entregar o roteiro a {{NOME_DONO}} antes de gerar arte.
3. **Visual.** Escolher UM estilo e manter em todos os slides: texto puro em HTML/CSS (rápido, nítido), post estilo rede social, jornal/notícia, ou ilustração. Paleta de 2 a 3 cores, uma fonte, margens iguais, contraste alto, tamanho de letra legível no celular.
4. **Arte.** Gerar cada slide como HTML/CSS 1080x1350 e exportar PNG com `browser.py screenshot`. Se for usar imagem gerada por IA, usar o gerador que {{NOME_DONO}} configurou; sem ele, ficar no HTML/CSS.
5. **Crítica antes de mostrar.** Conferir: gancho forte? um assunto só? erro de português? número conferido? texto cortado nas bordas? slide 1 funciona sozinho?
6. **Legenda.** 3 a 6 linhas, repete o gancho, termina com a pergunta ou ação. Hashtags só se {{NOME_DONO}} costuma usar.
7. **Entrega.** Mandar os PNGs e a legenda a {{NOME_DONO}} e esperar o OK. Publicar só com pedido explícito.

## Regras
- Sem depoimento falso, sem resultado inventado, sem logotipo de terceiro.
- Arquivos em `workspace/carrosseis/<data>-<tema>/`.
