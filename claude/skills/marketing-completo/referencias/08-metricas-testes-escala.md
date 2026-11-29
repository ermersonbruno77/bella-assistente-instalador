# 08. Métricas, testes A/B e escala

Quando carregar: analisar campanha, ler resultado, decidir testar, matar, esperar ou escalar. Todos os limiares de faixa são prática de mercado, não regra; a mediana da própria conta manda sobre qualquer faixa externa.

## 1. Regras de leitura (valem para toda métrica)
1. Trave as definições: CTR de LINK (não "todos os cliques"), conversão por VISITA, uma só fórmula de hold.
2. Calcule a mediana da própria conta por objetivo, formato e posicionamento (30 a 90 dias).
3. Volume mínimo: cerca de 1.000 impressões por anúncio para CTR; 100 cliques para conversão de página; 50 eventos por semana para CPA estável da conta.
4. Leia do topo para baixo: CPM, hook, hold, CTR de link, carregamento, conversão da página, checkout, CPA, ROAS.
5. Leia por semana (o gasto diário oscila bastante).
6. Compare a plataforma com a venda real (checkout ou CRM) e com o MER (receita total / gasto total de marketing).
7. Benchmark só do mesmo objetivo, país e período; moeda como ordem de grandeza.
8. Conta nova: baseline provisório do próprio lote, depois do piso de impressões; troque pela mediana quando juntar 30 dias.
Rodapé padrão de relatório: "CTR = cliques no link / impressões; conversão da página = compras / visitas; hold = fórmula X. Baseline = mediana dos últimos 60 dias desta conta. Faixas de mercado são referência, não regra."

## 2. Métricas por camada
- Entrega e criativo: CPM, CTR de link, CPC, hook rate, hold rate, frequência.
- Página e checkout: carregamento (meta: acima de uns 80% dos cliques chegam), clique no CTA, conversão da página, início e conclusão de checkout.
- Negócio: CPA, ROAS, MER, CAC, LTV, reembolso.
- E-mail: abertura (inflada por privacidade de leitura, olhe cliques), clique, descadastro, reclamação.

## 3. As quatro alavancas do CPA
CPA = CPM / (1000 x CTR de link x conversão da página x conversão do checkout) (forma simplificada). Quatro alavancas: custo de atenção (CPM), interesse (CTR), página, checkout e oferta. Melhore a que está mais quebrada, uma por vez.

## 4. Árvore de diagnóstico (primeira etapa quebrada)
Antes: confira volume mínimo e rastreio.
- Impressão: CPM 30% ou mais acima da mediana por 3 dias ou mais: sazonalidade, público ou posicionamento restrito, qualidade baixa, fadiga (CPM sobe, CTR cai), conjuntos sobrepostos. Frequência alta só importa se o CPA sobe e o CTR cai.
- Clique: hook baixo (abaixo de 20% no frio, ou 40% abaixo da mediana): reescreva os 3 primeiros segundos. Hook bom e hold fraco: reedite de 3 a 15 s. Ambos fracos: conceito. CTR baixo (25% ou mais abaixo da mediana): criativo e ângulo.
- Página: carregamento baixo (velocidade, redirecionamentos, pop-ups); clique no CTA baixo (promessa da primeira tela diferente da do anúncio, CTA invisível, falta de prova); conversão baixa (continuidade de mensagem, prova, clareza, formulário curto, intenção incompatível).
- Checkout: início baixo (preço, parcelas, garantia confusos); conclusão baixa (custos extras tardios, conta obrigatória, checkout longo, parcela diferente da do anúncio). Pix ou boleto não pago: recuperação só de quem deu contato.
- Pós-compra: reembolso alto (promessa maior que o produto, suporte lento); bump e upsell baixos (oferta fora de contexto, preço acima de 30% do principal); muitos leads e poucas vendas (qualidade do lead, resposta lenta).
| Sintoma | Causa provável | Primeiro teste |
|---|---|---|
| CPM subiu, CTR igual | leilão ou sazonalidade | esperar, ajustar meta |
| CTR caiu, CPM subiu | fadiga ou criativo | lote novo de conceitos diferentes |
| CTR bom, conversão ruim | página ou oferta | velocidade e continuidade |
| CTR e conversão ok, CPA alto | CPM caro ou ticket baixo | preço, bump, público amplo |
| ROAS bom na plataforma, caixa fraco | atribuição, reembolso, margem | MER e ROAS de equilíbrio |
Exemplo (inventado): CPM R$ 27 (mediana R$ 24, normal), hook 31% (28%), hold 14% (14%), CTR 1,6% (1,5%), carregamento 61% (86%), conversão 0,8% (1,0%). Causa: página lenta. Ação única: otimizar o topo da página, medir no celular, reler em 7 dias. Não mexa em anúncio nem orçamento.

## 5. Hipótese bem formada (modelo)
"Se [mudança], então [métrica] vai [direção e tamanho] porque [razão ligada ao diagnóstico]. Mede-se por [métrica], com [amostra], em [prazo]. Se não atingir, [decisão]." Uma variável por teste.

## 6. Régua única de leitura de criativo
Duas escalas de volume: 50 eventos por semana valem para a CONTA; a régua abaixo vale para a decisão POR ANÚNCIO. Nada autoriza concluir sobre a conta com 12 vendas.
| Decisão | Impressões por conceito | Gasto e tempo | Sinal exigido |
|---|---|---|---|
| Esperar | menos de 1.000 (hold só a partir de 1.500) | menos de 72 h | nada; sem gasto relevante é "não testado" |
| Matar | 1.500 ou mais | 72 h ou mais e gasto de 3x o CPA alvo (2x se o hook também é ruim) | zero venda com esse gasto; ou CPA ruim com piso de vendas (gasto equivalente a 3 ou mais vendas esperadas e menos de 10% de chance de ver tão poucas vendas se o anúncio valesse o alvo) |
| Reeditar o miolo | 1.500 ou mais | 72 h ou mais | hook normal e hold abaixo de 10%: reeditar de 3 a 15 s |
| Manter | 1.500 ou mais | semana corrida | na meta ou perto, gasto abaixo da mediana: deixar |
| Vencer | 5.000 ou mais | 7 dias ou mais, gasto acima da mediana | hook 40% acima da mediana e CPA na meta por 3 a 7 dias, confirmado em venda real |
Limiares fixos (frio): hook ruim abaixo de 20% de visualizações de 3 s / impressões, ou 40% abaixo da mediana; hold A (15 s / 3 s) abaixo de 10% é fraco e 15 a 25% é saudável; hold B (ThruPlays / 3 s) abaixo de 30% é fraco. Remarketing não se julga pelo hook do frio. Janelas: dias 1 e 2 não ler hold; dias 3 a 5 leitura direcional; dia 7 ou mais decisão; dia 14 ou mais com retenção 30% abaixo da semana 1 indica saturação.
Exemplo: CPA alvo R$ 243. Conceito X: 2.100 impressões, 74 h, R$ 520 gastos, zero compra, hook 17%, hold 6%: mate. Y: 1.800 impressões, hook 31%, hold 8%: reedite o miolo. Z: 6.200 impressões, 8 dias, hook 38% (mediana 26%), CPA R$ 214 por 5 dias, 4 vendas confirmadas: vencedor.
Erros: aplicar o piso de matar como piso de vencer; julgar remarketing pela faixa do frio; trocar de limiar no meio do lote.

## 7. Teste A/B de página e oferta
Amostra por variante aproximada: n = 16 x p x (1 - p) / d^2 (5% de significância, 80% de poder), com d = diferença absoluta mínima. Metade do efeito exige 4 vezes a amostra. Referência (base 3%): +10% relativo pede cerca de 53 mil por variante; +20%, cerca de 14 mil; +50%, cerca de 2,5 mil. Base 10% com +20%: cerca de 3,8 mil. Com pouco tráfego: teste efeito grande (30 a 50%), use métrica de topo validada depois com a de fundo, ou decida por bom senso e monitore.
Leitura: nível de 5% significa que, sem diferença real, 5% dos testes parecem "significativos" por acaso; não é "95% de chance de o B ser melhor".
Peeking: fixe amostra e duração antes e decida só no fim, em semanas completas (mínimo 1 a 2 semanas, ao menos um ciclo de compra). Olhar toda hora e parar ao ver significância infla o falso positivo (dezenas de por cento). Teste inconclusivo não ganha vencedor à força: registre "não detectamos diferença do tamanho do efeito mínimo", combine com teste de efeito maior ou decida e monitore. Com muitos anúncios, um "significativo" é frequentemente acaso: valide o vencedor em novo teste. Reavalie o ganho em 2 a 4 semanas (efeito novidade).

## 8. Teste de criativo na Meta
Duas rotas: lote de conceitos na própria campanha de venda (regras da régua §6) ou teste controlado oficial quando for preciso isolar uma variável. Um conceito por hipótese; mesma página e oferta; compare dentro da mesma campanha e janela.

## 9. Painel mínimo semanal
Gasto, impressões, CPM, hook, hold, CTR de link, visitas à página, conversão, checkouts, compras, CPA, ROAS, MER, reembolso, frequência, log de edições. Mediana e semáforo (verde: na meta ou melhor; amarelo: até 20% pior; vermelho: mais). Registre o que mudou na semana.

## 10. Relatório de campanha
Resumo em 3 linhas (resultado, decisão, risco); tabela de métricas com valor da plataforma, venda confirmada, mediana e semáforo; diagnóstico (primeira etapa quebrada, volume suficiente?); decisões com dono e data; próximo teste; perguntas em aberto. Limite de 250 palavras mais a tabela.

## 11. Escala: números de equilíbrio
Antes de escalar, escreva margem de contribuição, ROAS de equilíbrio, CPA máximo e CPA alvo (`02` §13). Glossário único:
- CPA de equilíbrio: receita por venda x margem / fator do imposto da mídia (sem lucro nem prejuízo).
- CPA máximo: o mesmo com a receita esperada (principal + bump + upsell); é o teto do portão.
- CPA alvo: fração do máximo (70% de partida).
- Teto por LTV (opcional): LTV em margem / 3, só com recompra medida; não substitui o máximo.
Regras: compare sempre com o CPA máximo, nunca com o ticket nem com o LTV; calcular sobre receita (sem margem) ou sem o imposto da mídia superestima o teto.
Margem líquida: desconte taxa da plataforma e gateway, imposto, afiliado, reembolso esperado e parcelamento absorvido.
CAC, LTV, LTV/CAC e payback: LTV = margem por cliente ao longo do tempo (ticket + recompra + upsell, em margem); LTV/CAC saudável costuma ficar acima de 3, mas não copie benchmark de assinatura de software; payback (meses para recuperar o CAC) decide o caixa.

## 12. Quando escalar
Todas por 5 a 7 dias: (1) CPA de média móvel de 7 dias menor ou igual a 70% do CPA máximo; (2) 50 ou mais eventos por semana sem aprendizado limitado; (3) 30 a 50 vendas na janela; (4) próximo lote de 5 ou mais conceitos pronto; (5) sinal confiável (pixel mais API, diferença plataforma x checkout explicável); (6) reembolso dentro da taxa usada na margem; (7) caixa e operação aguentam; (8) demanda com espaço (gasto não preso em remarketing).
Segurar (qualquer uma basta): ROAS bom só em remarketing; menos de 30 vendas; rastreio duvidoso; oferta sazonal sem criativo de reposição; LTV não comprovado com margem apertada; caixa curto; reembolso subindo; logo após lote ou edição significativa.

## 13. Como escalar
Passos pequenos: degraus de 15 a 20% a cada 2 ou 3 dias, ou 1% ao dia com teto (mais lento e seguro). Antes de cada degrau, confira o CPA marginal. Segure se o CPA de 7 dias passar 15 a 20% do alvo. Evento programado: programação de orçamento com campanha já fora do aprendizado. Um lote de criativo por semana; duplicar vencedora raramente é a resposta. Referência: R$ 100/dia com +20% a cada 3 dias chega a cerca de R$ 619/dia em 30 dias; +1% ao dia, cerca de 35% em 30 dias. Mais rápido que isso é aposta.
Plano de 4 semanas: semana 0 planilha e regra de parada; semana 1 orçamento fixo e lote de 5+ conceitos; semanas 2 e 3 degraus se tudo verde, com lote novo por semana; semana 4 CPA marginal da semana (saudável: continuar; senão, manter e investir em criativo).

## 14. Escala horizontal
Mais superfície: conceitos novos por persona e objeção, formatos novos, criador novo com briefing; ofertas com campanha e planilha próprias; um canal novo por vez (vídeo longo, vídeo curto, e-mail e mensagem para a base, afiliados com comissão e briefing de compliance); LTV por escada de valor, recompra e indicação. O canal que não fechar a margem em um mês é pausado. Confirme com venda real (conversão por visualização engana).

## 15. CPA marginal x médio
CPA médio esconde o custo do último real investido. CPA marginal = variação do gasto / variação das vendas entre dois degraus. Exemplo: gasto de R$ 6.000 para R$ 8.000 e vendas de 30 para 34: marginal R$ 500 por venda extra contra médio R$ 235; acima do máximo, o degrau não se paga. Se orçamento e lote novo mudaram na mesma janela, o marginal não vale (a mudança não se atribui ao orçamento): compare por anúncio.

## 16. Fadiga e teto
Fadiga: CPM e frequência sobem, CTR e hold caem, CPA sobe. Diferencie de criativo limitado (nunca rendeu). Prevenção: lote novo semanal, conceitos diferentes, banco de ganchos. Teto de investimento: o ponto em que o CPA marginal toca o máximo, ou em que o nicho satura (frequência alta, alcance esgotado). Sazonalidade: eventos do calendário do seu nicho mudam CPM e conversão; planeje criativo de reposição e orçamento programado.
