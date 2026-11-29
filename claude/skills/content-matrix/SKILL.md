---
name: content-matrix
description: Gera mais de 32 ideias de posts numa única tabela, cruzando os pilares de conteúdo de {{NOME_DONO}} com 8 formatos comprovados. Use quando pedirem "me dá ideias de post", "matriz de conteúdo", "sobre o que eu deveria postar", "ideação de conteúdo" ou "monta meu conteúdo do mês". Usa about-me.md e voice.md do projeto se existirem; senão pergunta.
---

# Matriz de Conteúdo

Ao ser acionada, vá direto ao Passo 1, sem resumir a skill.

## Passo 1. Coletar informações
- Se existir about-me.md no projeto, leia, use para descrever {{NOME_DONO}} e diga o que puxou. Senão peça pelo menos dois parágrafos: quem é, o que faz, sobre o que gosta de falar.
- Pergunte (AskUserQuestion) como definir os pilares: digitar os próprios (3 a 5), puxar do voice.md, ou deixar a assistente sugerir 4 a partir do about-me.md (e confirmar antes de seguir). Menos de 3 pilares: peça mais.

## Passo 2. Montar a matriz
Tabela markdown. Linhas: 3 a 5 pilares. Colunas, sempre nesta ordem, os 8 formatos:
1. Acionável: passo a passo ultra específico que ensina a fazer algo.
2. Motivacional: história inspiradora de alguém que fez algo extraordinário no nicho.
3. Analítico: destrincha por que algo funciona.
4. Contrário: vai contra o conselho comum e sustenta o ponto.
5. Observação: tendência escondida ou pouco comentada.
6. X vs Y: compara duas coisas (ferramentas, métodos, estilos).
7. Presente vs Futuro: estado atual versus previsão específica, com o porquê.
8. Lista: recursos, dicas, erros, lições ou passos.

Cada célula é uma manchete específica para aquele pilar e aquele formato, nunca um tema genérico, e nunca repetida entre pilares. Bom: "A fórmula de gancho de 3 linhas que mudou meus posts". Ruim: "Ganchos".

## Passo 3. Entregar
Não envolva a tabela em bloco de código.
- Em chat com gráfico interativo: renderize como tabela/widget interativo.
- Com acesso a arquivos: salve em content-matrix-AAAA-MM-DD.md na pasta de trabalho e mostre a mesma tabela inline; confirme o caminho.
- Sem nada disso: tabela markdown simples inline.
Feche com uma frase apontando a ideia mais forte da matriz e por quê.

## Passo 4. Próximo passo
Pergunte qual célula (pilar x formato) virar post completo, para a skill de escrever ou formatar post. Se houver arquivo, ofereça anexar o post nele.

## Regras
- 3 a 5 pilares (mais que 5 dilui).
- Ajuste a linguagem ao voice.md, se existir. Português do Brasil. Sem travessões.
