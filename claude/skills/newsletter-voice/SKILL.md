---
name: newsletter-voice
description: Monta as instruções de escrita de newsletter do projeto, gerando o arquivo newsletter-voice.md. Roda depois da skill voice-builder. Funciona com edições anteriores de {{NOME_DONO}} (analisa padrões) ou, sem elas, a partir de 6 arquétipos ajustados à voz dele. Use quando pedirem "monta minha voz de newsletter", "aprende meu estilo de newsletter", "configura meu sistema de newsletter" ou colarem edições pedindo análise.
---

# Voz de Newsletter

## Pré-requisitos
Procure voice.md e about-me.md na raiz do projeto. Se faltar algum, diga que a voz de newsletter se apoia no perfil de voz geral, peça para rodar antes a skill voice-builder, e pare. Se existirem, leia os dois e siga.

## Passo 1. Há exemplos?
Pergunte se {{NOME_DONO}} tem 2 ou 3 edições passadas para analisar (colar aqui) ou se prefere "arquétipo".
- 2 ou mais edições: Passo 2a.
- "arquétipo": Passo 2b.
- Só 1 edição: peça mais uma; se não houver, ofereça usá-la como referência no modo arquétipo (um exemplo não revela padrão).

## Passo 2a. Análise por exemplos
Leia tudo. Registre só padrões repetidos entre edições, não manias isoladas:
- Abertura: o que fazem as 3 primeiras frases, tamanho antes da primeira quebra, movimento de credibilidade, promessa de valor.
- Estrutura: montagem do problema, framework nomeado ou prosa, passos ou argumento contínuo, exemplos, bônus, fechamento e assinatura.
- Dados: números por edição, atribuição de fontes, proporção exemplo x abstração, admissão de limites.
- Formatação: cabeçalhos, listas, negrito/itálico, prompts ou citações, marcadores visuais.
- Tamanho: faixa total e por seção.
- Marcas próprias: dicas, fechamentos voltados ao futuro, frase de assinatura recorrente, transparência sobre o processo.
- Ausências: palavras, construções, fechamentos e assuntos que nunca aparecem.
Siga ao Passo 3.

## Passo 2b. Arquétipo
Pergunte (AskUserQuestion) qual arquétipo: Tutorial com dados, Ensaio contrário, Dissecação de caso, Digest curado, Ensaio pessoal, Entrevista ou perfil. Carregue os padrões de references/archetypes.md, ajuste cada campo com voice.md e about-me.md, e sinalize no arquivo que são padrões de arquétipo, a revisitar após 5 edições publicadas.

## Passo 3. Escrever newsletter-voice.md (800 a 1.200 palavras, na raiz do projeto)
Seções:
1. Origem (baseada em X edições, ou arquétipo ajustado)
2. Público e propósito (2 a 3 frases, de about-me.md e voice.md)
3. Princípios de voz (3 a 5, frases curtas afirmativas)
4. Fórmula de abertura (2 modelos com marcadores entre colchetes e meta de palavras)
5. Fluxo de seções (5 a 8 seções, o que cada uma faz e quanto dura)
6. Dados e evidências (regras: ex. toda afirmação com número, fontes no texto)
7. Regras de formatação
8. Fechamento e assinatura (só assinatura que se repita em 2 ou mais exemplos; não invente)
9. O que esta newsletter nunca faz (3 a 5 comportamentos)
10. Tamanho (meta padrão e, se houver, meta de guias longos)
Sem enchimento genérico. Se os exemplos não cobrirem algo, escreva "sem padrão claro entre os exemplos".

## Passo 4. Entregar
Avise que o arquivo está na raiz com about-me.md e voice.md e que, para escrever uma edição, basta pedir "escreve uma newsletter". No modo arquétipo, lembre de refazer com edições reais após cerca de 5 publicadas.

## Regras
- Exija voice.md e about-me.md antes de rodar.
- Mínimo de 2 exemplos no modo por exemplos.
- Não invente sinais de voz, não duplique conteúdo do voice.md (referencie), não embuta nomes, URLs ou assinaturas que não se repitam em 2 ou mais exemplos.
- Ausências ficam numa seção única do próprio arquivo, sem lista separada de palavras proibidas.
- Português do Brasil natural. Sem travessões em arquivos ou rascunhos.
