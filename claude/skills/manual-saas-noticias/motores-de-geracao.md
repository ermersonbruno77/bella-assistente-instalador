# Motores de geracao

## Roteiro de video em 5 atos (~680 palavras, ~3 min gravado, ~2:20 apos aceleracao 1,3x)
Ordem fixa: **Gancho** (~70 palavras, loop de curiosidade nos 3 primeiros segundos, nunca comecar se apresentando) -> **O Buraco** (~110, a dor especifica do nicho, descrita por dentro) -> **A Virada** (~150, a descoberta ou resultado com prova e numero especifico, mostra que virou sem virar tutorial) -> **O Caos** (~150, pico de tensao: o custo de ficar parado; aperta e solta rapido) -> **CTA** (~60, leve, logo apos o pico: comentar uma palavra-chave e compartilhar) -> **A Recompensa** (~60, fecha o loop aberto no gancho; vem depois do CTA de proposito) -> **Fechamento** (~30, arremate curto).
Principio: o fenomeno e o protagonista, a pessoa e parte do movimento; tom de amigo que entende do assunto; nunca parece anuncio.
Papel da noticia: manchete surpreendente vira o gancho; manchete de resultado/numero vira a prova da virada. O nicho define a dor; a oferta da conta define o CTA.
Producao: entregar em blocos de teleprompter de 25 a 35 palavras (~22 a 27 blocos); duracao gravada = palavras/150 min, final = x0,77. CTA tem de ficar depois do ultimo bloco do Caos e antes do primeiro da Recompensa. Anti-repeticao: hash do tema por roteiro e checagem de colisao entre contas do mesmo nicho; colidiu, regera com outro angulo.
Validador reprova: total fora de 620-720 palavras, bloco fora da faixa, CTA fora da janela, virada sem numero.
Saida: JSON (atos, blocos, duracoes, tema_hash).

## Carrossel (7 a 10 cards, 1080x1350)
Card 1 gancho (promessa clara, pouco texto); cards intermediarios educativos, **uma ideia por card** (contexto, o fato, o numero isolado, o risco de ignorar, como comecar); penultimo recap em 3 a 5 topicos; ultimo CTA unico e leve.
Etapas: (1) prompt de planejamento devolve JSON card a card (titulo, corpo, intencao visual); (2) prompt de imagem por card com identidade visual fixa da conta (paleta, estilo, enquadramento, area segura para texto); (3) geracao com orquestrador: numeracao, retry, fallback entre motores, salvar em armazenamento privado; (4) revisao no painel.

## Artigo (800 a 1500 palavras)
Tres tipos: analise/opiniao (fato grande com recorte do nicho), tutorial (noticia que carrega uma acao), resumo semanal (varias noticias pequenas).
Estrutura: 3 variacoes de titulo; abertura que liga a noticia a dor do nicho; desenvolvimento em subtitulos com prosa corrida; secao de aplicacao pratica; fechamento com o CTA configuravel da conta; SEO basico (slug limpo, meta description ate 160 caracteres, palavras-chave naturais).
Regras de voz: criativo, fluido, humano; sem travessoes; sem dois-pontos para introduzir lista; sem muletas de IA ("vale ressaltar", "em suma", "basicamente").
Regras de citacao (inegociaveis): citacao direta com menos de 15 palavras, no maximo uma por fonte; parafrasear de verdade; afirmacao sem fonte confiavel nao entra; sempre linkar a noticia original.
Qualidade: segundo prompt de revisao automatica e validacoes em codigo (faixa de palavras, citacoes, link da fonte, ausencia de travessao).
