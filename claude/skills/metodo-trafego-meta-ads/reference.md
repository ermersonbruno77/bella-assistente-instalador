# reference.md: tráfego pago Meta Ads (mapa do conector oficial)

Memória de gestor de tráfego. Fontes oficiais a consultar sempre que houver dúvida: a página de produto dos conectores de IA para anúncios da Meta, a Central de Ajuda da Meta (gerenciar anúncios por agente de IA) e a documentação da Marketing API (criação básica de anúncio). Procure esses títulos no site da Meta para a versão vigente.

O conector é autenticado pela Meta (OAuth), sem credencial de desenvolvedor, sem chave de API e sem código. Cobre Facebook e Instagram Ads (não cobre outras plataformas de anúncio). Tem limite de chamadas por hora por conta e pode dar acesso de escrita sem rascunho nem desfazer: confirme com {{NOME_DONO}} antes de ativar ou gastar.

## 1. Estrutura de uma campanha
Hierarquia: Campanha, Conjunto (ad set), Anúncio (ad), Criativo.
- Campanha: define o objetivo e, se CBO, o orçamento. Objetivos: reconhecimento, tráfego, engajamento, leads, vendas, promoção de app. Nunca objetivos legados.
- Conjunto: público, posicionamentos, agenda e o orçamento se ABO. Para vendas com site, o objeto promovido com o ID do pixel é OBRIGATÓRIO. Orçamento na campanha e no conjunto são mutuamente exclusivos.
- Anúncio: liga o conjunto ao criativo. Exige conjunto, nome e criativo.
- Criativo: a peça (imagem ou vídeo mais texto). Precisa da Página (Facebook ou Instagram) vinculada.
- IDs envolvidos: conta de anúncios, Página, pixel ou conjunto de dados. Todos descobertos pelas ferramentas de descoberta.

## 2. Famílias de ferramentas do conector
Os nomes exatos variam por versão; consulte a lista que o conector expõe. Famílias:
- Descoberta: listar contas de anúncios (verifique se a conta está habilitada para MCP; se não, não use) e Páginas do negócio.
- Criação (tudo nasce pausado; ativar é chamada separada, com confirmação): criar campanha, conjunto, anúncio e criativo; atualizar entidade (para pausar, definir status pausado); ativar entidade (a hierarquia inteira precisa estar ativa para entregar; ative de cima para baixo; sempre com confirmação).
- Relatório: leitura principal de entidades e métricas, definindo nível, campos (incluir id e nome), filtros, ordenação, quebras e período. Para topo e fundo do ranking, duas chamadas com ordenação invertida.
- Insights analíticos: contexto do anunciante (use no início), tendência de desempenho (custos, ROAS, CTR, conversão), sinal de anomalia (observação, não causa), benchmarks de leilão e de setor, score de oportunidade (0 a 100, nível de conta; recomendações por pontos; nunca atribuir a campanha).
- Diagnóstico: erros de entrega (só bloqueios duros, não desempenho) e artigos da Central de Ajuda para conceitos e políticas.
- Catálogo (exige permissão de gestão de catálogo): listar antes de criar (regra de um catálogo), criar, detalhes, diagnósticos (corrigir obrigatórios primeiro, depois oportunidades), regras de feed, produtos (filtro por SKU alfanumérico), conjuntos de produtos, detalhes do feed.
- Conjuntos de dados, pixel e API de conversões: detalhes e status (atenção ao último disparo antigo), qualidade (correspondência de eventos, chaves, atualização) e estatísticas (janela máxima curta, com carimbos de tempo no formato exigido pela ferramenta).

## 3. Fluxos de trabalho típicos
- Auditoria: contas, score de oportunidade, anomalias, benchmarks de leilão e de setor, erros de entrega.
- Criar campanha de vendas com pixel: contas, Página, criar campanha (ABO sem orçamento), criar conjunto (com pixel no objeto promovido), criar anúncio, revisar, com o OK explícito de {{NOME_DONO}} ativar (campanha, conjunto, anúncio, nessa ordem).
- Não entrega: ler os filhos com zero impressão, erros de entrega, benchmarks de leilão, qualidade e estatística do conjunto de dados se for conversão.
- Catálogo: listar catálogos, detalhes, diagnósticos obrigatórios, depois oportunidades, depois feed e regras.

## 4. Erros comuns (evite)
- Ativar ou mudar orçamento sem confirmação (gasta dinheiro real).
- Objetivo legado.
- Orçamento de campanha somado a orçamento no conjunto.
- Vendas em site sem pixel no objeto promovido.
- Atribuir o score de oportunidade a campanha, conjunto ou anúncio (é de conta).
- Criar catálogo sem listar os existentes (perde sinal).
- Confundir identificador alfanumérico de SKU com identificador numérico longo da plataforma.
- Janela de estatística acima do máximo ou carimbo de tempo no formato errado.
- Editar o tempo todo: cada edição significativa pode reiniciar o aprendizado; mexa em lote e registre.

## 5. Leitura de resultado e decisão
Compare sempre com a mediana da própria conta e com o CPA máximo calculado pela margem real (ver a skill `marketing-completo`, arquivos de escala e métricas). Decida por anúncio com piso de impressões, gasto e tempo; por conta, com volume de eventos. Sem volume, a resposta honesta é "inconclusivo, e eis o que fazer para chegar lá".
