---
name: analytics-dashboard
description: Transforma uma exportação do LinkedIn Analytics (xlsx) num dashboard React interativo de tema escuro, mais uma análise estratégica escrita com 5 recomendações de conteúdo baseadas em dados. Use quando {{NOME_DONO}} pedir "analisa meu linkedin", "analytics do linkedin", "monta meu dashboard", "revisa meu desempenho" ou enviar um arquivo de exportação do LinkedIn Analytics.
---

# Dashboard de Analytics

Ao ser acionada, vá direto ao Passo 1, sem resumir a skill.

## Passo 1. Pegar o arquivo
Peça a exportação do LinkedIn Analytics em xlsx. Se {{NOME_DONO}} não souber obter: no LinkedIn Analytics, definir o intervalo (30, 60 ou 90 dias) e usar Exportar no canto superior direito. Espere o envio.

## Passo 2. Ler os dados
Leia todas as abas. Esperadas:
- DISCOVERY: impressões e alcance gerais
- ENGAGEMENT: impressões e engajamentos por dia
- TOP POSTS: top 50 por engajamentos e por impressões (duas tabelas; junte num conjunto único por post e remova duplicatas)
- FOLLOWERS: novos seguidores por dia e total
- DEMOGRAPHICS: cargos, localização, setor, senioridade, tamanho de empresa, principais empresas

Limpe cabeçalhos bagunçados. Se faltar coluna ou o intervalo de datas for estranho, avise em vez de contornar em silêncio.

## Passo 3. Dashboard interativo
Gere um único componente React com Recharts, tema escuro (fundo #0f1117) e cores de destaque de alto contraste. Painéis, nesta ordem:
1. Cards de destaque: total de impressões, alcance, novos seguidores, média diária de impressões, média diária de engajamentos, taxa média de engajamento (engajamentos / impressões), total de posts rastreados. Total de seguidores em destaque no topo.
2. Tendência de engajamento (linhas): impressões no eixo esquerdo, engajamentos no direito, com marcadores nos 3 maiores picos.
3. Crescimento de seguidores (área): novos por dia, média móvel de 7 dias e ganho acumulado.
4. Dispersão de posts (x = impressões, y = engajamentos), em quatro quadrantes por cor: Estrelas (alto alcance, alto engajamento), Viral mas raso (alto alcance, baixo engajamento), Ouro de nicho (baixo alcance, alto engajamento), Abaixo do esperado. Hover mostra URL e data.
5. Mapa de calor por dia da semana (média de impressões e engajamentos, dias mais fortes destacados).
6. Barras de audiência: cargos, setores, senioridade, tamanho de empresa, localizações.

Formatação: números abreviados ("67 mil", "1,2 mi"), layout responsivo.

## Passo 4. Análise escrita (abaixo do dashboard)
- Resumo de desempenho: trajetória (crescendo, estável ou caindo), taxa de engajamento atual versus referências de mercado para contas do mesmo porte.
- Padrões dos melhores posts: top 10 por impressões e top 10 por engajamentos; dia, época do mês, temas. O que significa muito alcance com pouco engajamento e o inverso.
- Encaixe entre audiência e conteúdo: público central, temas e formatos que ressoam, segmentos a reforçar ou evitar.
- Velocidade de crescimento: média diária de seguidores e projeção para 30, 60 e 90 dias no ritmo atual.
- Dia e horário: melhores dias para impressões e para engajamento; agenda sugerida.
- 5 recomendações de conteúdo, cada uma com ângulo, por que os dados sustentam, segmento-alvo e impacto esperado.

## Passo 5. Próximo passo
Ofereça escrever uma das 5 recomendações como post completo (skill de escrever ou de formatar post).

## Regras
- Números, não adjetivos ("engajamento de 2,3%", não "saudável").
- Nunca invente métrica que não esteja na exportação.
- Direto, sem enrolação. Sem travessões. Português do Brasil, salvo se voice.md disser outro idioma.
- Recomende repetir todo mês: padrões só aparecem com o tempo.
