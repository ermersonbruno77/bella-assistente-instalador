---
name: metodo-plano-negocios-aluno
description: Roteiro para montar um plano de negocios personalizado para um empreendedor (diagnostico, nicho, posicionamento, escada de valor, funis, operacao com agentes, projecao de faturamento e roadmap de 90 dias). Use quando {{NOME_DONO}} pedir plano de negocios, diagnostico de oferta ou roteiro de crescimento para uma pessoa.
---

# Plano de negocios personalizado

Resumo do metodo, em palavras proprias. {{NOME_ASSISTENTE}} conduz, valida e entrega a {{NOME_DONO}}. Sem dado completo nao ha plano: nao chutar.

## 1. Entradas (coletar antes de comecar)
Identificacao e redes; faturamento medio dos ultimos 3 meses, margem, custos fixos, reserva e verba de anuncios; time e ferramentas; nicho atual e desejado, produtos, precos e volumes; historico e diferencial real; metas de 6 e 12 meses e estilo de vida desejado; horas semanais e equipamento; habilidades (falar, escrever, vender, ensinar, estrategia, tecnologia); travas e medos; como se apresenta hoje.

## 2. Pipeline (8 etapas)
1. **Diagnostico em 4 pilares** (marca, mercado, auditoria, direcao), nota 0 a 100 cada, media como nota total. Faixas de nota: 0-30 generico, 31-60 em formacao, 61-80 claro, 81-100 dominante.
2. **Nicho**: manter, refinar o subnicho ou (raramente) mudar. Cinco criterios de 0 a 10 (dor latente, disposicao a pagar, acesso ao publico, aderencia a historia da pessoa, concorrencia/espaco); soma maxima 50, abaixo de 30 repensar.
3. **Posicionamento de resultado, nao de tecnologia.** Frase: "Eu ajudo [publico especifico] a [resultado mensuravel] em [prazo ou metodo] sem [dor evitada]". A tecnologia e o como, nao o que.
4. **Escada de valor, 4 niveis minimos**: entrada (R$ 0 a 300: isca, produto de baixo valor), principal (R$ 500 a 3.000: curso, comunidade, treinamento em grupo), avancado (R$ 5.000 a 25.000) e alto valor.
5. **Funis**: 2 a 3 por produto (anuncio direto; isca + sequencia de e-mail; lancamento semente; lancamento interno; video de vendas ou webinario; aplicacao com atendimento + fechamento humano; prospeccao ativa; comunidade aberta). Para cada funil: etapas, conversao esperada, custo de aquisicao, investimento e ferramentas.
6. **Operacao com agentes**, em ordem: mes 1 atendimento e qualificacao; mes 2 conteudo; mes 3 trafego; mes 4+ pre-qualificacao para o fechador humano.
7. **Projecao em 3 cenarios** (conservador: 60% do plano executado; moderado: 80%; agressivo: 100% com alavancas), cada um com premissas escritas, mensal e anual.
8. **Roadmap de 90 dias**, semana a semana (12 semanas): mes 1 fundacao (oferta, pagina, CRM, atendimento automatizado, 7 conteudos pilares), mes 2 tracao, mes 3 escala; cada mes com objetivo, metricas e checkpoint. Fechar com 3 a 5 acoes para a semana atual.

## 3. Entrega: site do plano
Pagina em abas, tema escuro, vanilla JS, responsiva (abas viram rolagem horizontal abaixo de 768 px). Cabecalho com inicial, nome, nicho e meta de 12 meses; barra com as 4 notas e a total; barra de numeros (faturamento atual, metas, crescimento, investimento sugerido, retorno alvo). Abas: resumo executivo, marca, mercado, auditoria, direcao, posicionamento, escada de valor, funis, operacao com agentes, projecao de 12 meses (grafico), roadmap de 90 dias, proximos passos.
Tokens de exemplo: fundo `#07070f`, cartoes `#0e0e1a` com borda translucida, destaque `#fbbf24`, cartoes com raio 12 px, transicoes de 200 ms.

## 4. Regras inviolaveis
1. Repositorio sempre privado (o plano tem dados sensiveis).
2. Portugues do Brasil com acentuacao completa e sem travessoes.
3. Valor acima de R$ 2.000 exige atendimento automatizado + fechamento humano.
4. Cada produto com 2 a 3 funis; escada com 4 niveis minimos.
5. Nicho precisa de ligacao real com a historia da pessoa; nunca criar nicho ficticio.
6. Projecao sempre com 3 cenarios e premissas.
7. Site no ar (status 200) antes da entrega; tudo salvo localmente antes de publicar.
8. Roadmap semana a semana e proximos passos no fim.

## 5. Checklist
Diagnostico com 4 notas; nicho com criterios pontuados; frase de posicionamento; escada completa; funis por produto; agentes em ordem; 3 cenarios; 12 semanas; site responsivo no ar; arquivos salvos.

## Credenciais
```
LLM_API_KEY=       # preencher; nunca commitar
HOSTING_CHAVE=     # preencher; nunca commitar
DNS_CHAVE=         # preencher; nunca commitar
```
