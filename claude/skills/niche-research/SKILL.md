---
name: niche-research
description: Levanta as 20 histórias mais relevantes de um nicho nos últimos 7 dias, com datas verificadas, links reais e ângulos prontos para compartilhar, dirigindo um navegador como um pesquisador humano. Use quando {{NOME_DONO}} pedir "pesquisa meu nicho", "o que tá em alta", "acha histórias", "as notícias da semana" ou "pesquisa de conteúdo". Precisa de navegação ao vivo.
---

# Pesquisa de Nicho

Ao ser acionada, vá direto ao Passo 1, sem resumir o método.

## Pré-requisitos (navegação ao vivo)
Ordem de preferência: (1) navegador com IA habilitado, com permissão para a aba atual (se faltar, peça para habilitar e abrir uma aba em branco); (2) automação de navegador via Playwright; (3) ferramentas de busca e leitura na web, menos completas para rolar feeds. Use o melhor caminho disponível.

## Passo 1. Nicho
Pergunte (AskUserQuestion): {{NOME_DONO}} digita o nicho, ou usa o nicho e público do about-me.md (se o arquivo não existir ou não trouxer nicho claro, peça para digitar).

## Passo 2. Navegar como pesquisador
Confira a data de publicação de cada item e exclua, sem exceção, o que tiver mais de 7 dias.
- Reddit: rolar o feed da home e o da seção popular, carregar mais posts, abrir os relevantes, conferir o "postado há X dias", e explorar subreddits do nicho que aparecerem.
- X (Twitter): rolar o feed Para Você por várias telas, abrir threads inteiras relevantes, conferir a data de cada uma, descartar o que for antigo mesmo com muito engajamento.
- Busca na web, uma a uma, filtrando pela última semana: "[nicho] notícias", "[nicho] lançamento", "[nicho] polêmica", "[nicho] pesquisa", "[nicho] regulação". Abra os melhores resultados, localize a data visível; sem data clara ou fora da janela, exclua.

## Passo 3. Sintetizar em temas
Agrupe itens relacionados (discussão nas redes e cobertura jornalística). Escolha temas com pelo menos dois sinais: forte atenção, debate claro, informação nova, implicações reais para o nicho. Meta: 20 temas; menos se o material for limitado.

## Passo 4. Saída
Primeira linha: "Em DD/MM/AAAA". Depois uma tabela markdown, sem texto fora dela, com as colunas:
| Tema / História emergente | Plataformas (Reddit, X, Notícias) | Principais comunidades / contas / fontes | Links representativos | Sinais de atenção | O que está acontecendo ou sendo debatido | Por que importa pro [NICHO] | Ângulo pra compartilhar |

## Passo 5. Próximo passo
Pergunte qual linha virar post de LinkedIn (skill de escrever post ou de formatar post).

## Regras
- Nunca invente links, métricas ou datas; verifique cada data antes de incluir.
- Exclua tudo com mais de 7 dias.
- Só a tabela no final. Se passarem menos de 20 temas, diga, sem encher com itens fracos.
- Se faltar navegação adequada para rolar Reddit e X, diga o que falta em vez de fingir a varredura.
- Português do Brasil, datas DD/MM/AAAA. Sem travessões.
