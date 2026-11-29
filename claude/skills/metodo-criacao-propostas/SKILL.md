---
name: metodo-criacao-propostas
description: Transforma a transcricao de uma conversa comercial em uma proposta como site dedicado (HTML estatico, abas, entregaveis marcaveis, plano de acao, investimento) publicado em endereco proprio do cliente. Use quando {{NOME_DONO}} pedir proposta comercial depois de uma reuniao de venda.
---

# Proposta comercial em formato de site

Resumo do metodo, em palavras proprias. {{NOME_ASSISTENTE}} coordena, valida e entrega o link a {{NOME_DONO}}.

A proposta nao e PDF nem slide: e um site unico por cliente (ex.: `nomedocliente.seudominio.com`, exemplo), legivel no celular, que funciona como vendedor silencioso. Producao total de 1 a 3 horas; a maior parte e o conteudo, o resto e mecanico.

## Pipeline (7 etapas)
1. **Transcricao** da reuniao (Whisper local ou servico equivalente).
2. **Extracao** (a etapa mais importante). Ler tudo e registrar: nome e grafia da empresa, nicho, produtos e ticket, faturamento, time, dor central (nas palavras do cliente), objetivo de 12 meses, o que foi sugerido por {{NOME_DONO}}, precos oferecidos, reacao, proximos passos, preferencias visuais. Montar um diagnostico curto e validar com {{NOME_DONO}} antes de gerar.
3. **Geracao do HTML** personalizado, a partir do template (abaixo).
4. **Repositorio privado** (nunca publico), branch `main`, autor e committer corretos conforme a hospedagem exige.
5. **Publicacao** em hospedagem estatica, com dominio proprio do cliente.
6. **DNS** apontando o subdominio (sem proxy quando a hospedagem exigir SSL proprio).
7. **Registro** em um painel interno de propostas, imediatamente apos a entrega.

## Regras de extracao
- Nunca atribuir ao cliente falas de {{NOME_DONO}}, e vice-versa.
- Separar o que o cliente quer de fato do que foi apenas sugerido (o sugerido entra como opcional).
- Tangibilizar tudo o que foi discutido (app: telas e funcoes; agente: papel e integracoes; evento: formato).
- Se houver software, mostrar o valor de mercado de contratar separadamente.

## Estrutura (6 a 9 abas)
1. **Visao geral** (sempre primeira): quem e o cliente, diagnostico em duas colunas (o que funciona / o que muda), solucao em 3 a 5 pilares, destaque com a tese central.
2. **Abas intermediarias** conforme o caso: ecossistema de produtos, automacao, concorrencia, frentes de receita, simulador de retorno, estudos de caso, pesquisa de mercado.
3. **Entregaveis**: lista agrupada por categoria, com caixas marcaveis (persistidas no navegador) e barra de progresso.
4. **Plano de acao**: 7 a 9 fases colapsaveis com periodos e um grafico de Gantt no fim.
5. **Investimento** (ultima): numeros da duracao, duas ou tres opcoes lado a lado, quem entrega, projecao de retorno, validade, proximos passos. Variantes sem preco: "Parceria"; planos de quem ja comprou e briefings internos nao levam esta aba.

## Layout
Duas geracoes aceitas: escuro sofisticado e claro corporativo. Componentes: barra de navegacao fixa que aparece ao rolar, abas centralizadas, cartoes, alternador claro/escuro, animacoes suaves de entrada, botao de voltar ao topo apos 400 px, responsivo ate 480 px, fontes web. Cor de destaque ajustada ao nicho do cliente.

## Precificacao (valores de referencia, sempre validar com {{NOME_DONO}})
- Apresentar sempre 2 a 3 opcoes, nunca uma so.
- Validade de 7 dias visivel; forma de pagamento explicita (a vista com desconto ou parcelado).
- Setup separado de mensalidade quando houver manutencao; parcela nao e marco de entrega.
- Ancorar antes de mostrar o preco: custo de equipe interna, custo de agencia, retorno projetado, lista do que esta incluso.
- Nunca inventar preco que nao foi pedido; so as modalidades pedidas entram.

## Regras de conteudo
Portugues do Brasil com acentuacao completa; sem travessoes; tom profissional e acessivel; nada de informacao pessoal ou sensivel do cliente que nao seja pertinente; nome do cliente em varios pontos (cabecalho, texto, rodape, titulo da pagina, chave de armazenamento local).

## Checklist antes de enviar
- [ ] Acentuacao correta, zero travessoes, nenhuma fala atribuida errado
- [ ] Modalidades e precos conforme combinado; validade e pagamento visiveis
- [ ] Abas, caixas marcaveis, barra de progresso, fases colapsaveis e Gantt funcionando
- [ ] Mobile testado; fontes carregando
- [ ] Repositorio privado, deploy pronto, dominio com HTTPS abrindo
- [ ] Link enviado com o protocolo seguro na frente; fallback da hospedagem disponivel
- [ ] Painel de propostas atualizado

## Credenciais
Todas por variavel de ambiente, vazias aqui:
```
GIT_CHAVE=       # preencher; nunca commitar
HOSTING_CHAVE=   # preencher; nunca commitar
DNS_CHAVE=       # preencher; nunca commitar
```
