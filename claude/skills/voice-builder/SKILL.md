---
name: voice-builder
description: Constrói um perfil de voz dentro do projeto a partir de uma entrevista curta com {{NOME_DONO}} mais 3 a 5 amostras de escrita, para qualquer formato (posts, newsletters, ensaios, e-mails, blog). Use no começo de um projeto de conteúdo ou quando pedirem "construa minha voz", "aprenda minha voz", "treine na minha escrita", "quero que você soe como eu". Produz dois arquivos na raiz do projeto, about-me.md e voice.md.
---

# Construtor de Voz

## Início automático
Ao ser acionada, a PRÓXIMA mensagem já é a entrevista do Passo 1. Não resuma a skill, não explique, não peça permissão, não confirme instalação.

## Passo 1. Entrevista "Sobre Mim"
Use a ferramenta AskUserQuestion (formulário), máximo de 4 perguntas por chamada, em dois lotes consecutivos.

Lote 1:
1. Nome e o que faz (opções: fundador, líder de marketing, criador, líder de vendas, outro).
2. Para quem escreve (fundadores e CEOs, profissionais de marketing, quem busca emprego, outros profissionais).
3. 3 a 5 temas pelos quais quer ser conhecido (múltipla escolha: IA e automação, marketing, liderança, marca pessoal, outros).
4. Ponto de vista contrário ao setor (quase todo conselho está errado; as pessoas complicam demais; uma grande virada está chegando).

Lote 2 (logo após as respostas, sem comentário):
5. O que quer que pensem ao ver seu nome (é prático, é honesto, está na frente).
6. Sobre o que se recusa a escrever (política, vida pessoal, concorrentes).

Se algo vier em branco, repita só essa pergunta no chat.

## Passo 2. Escrever about-me.md (na raiz, menos de 300 palavras)
Seções: Nome e papel; Audiência (2 a 3 frases); Pilares de tema (3 a 5, uma linha cada); Ponto de vista (afirmação clara); Promessa de marca; Fora de cogitação.

## Passo 3. Pedir amostras
Peça 3 a 5 textos já publicados (próprios ou de voz admirada), um por mensagem ou todos juntos. Mínimo de 3. Se {{NOME_DONO}} digitar "usar amostras", carregue references/conteudo-exemplo.md e avise que é um conjunto genérico, substituível depois.

## Passo 4. Analisar as amostras
Procure padrões entre amostras, não manias isoladas:
- Voz: tamanho médio de frase, ritmo de parágrafos, estilo de gancho (contrário, pergunta, dado, história, confissão, observação), ponto de vista, tom, frases recorrentes, estilo de CTA.
- Estrutura: faixa de tamanho, listas versus prosa, abertura, fechamento, transições.
- Tema: assuntos recorrentes, audiência aparente, o que defende.
- Ausências: palavras e pontuação que nunca aparecem (ex.: travessão em 0 de 5), ganchos nunca usados, tons e estruturas evitados.

## Passo 5. Escrever voice.md (na raiz, menos de 500 palavras)
Seções: De quem eu soo (2 a 3 frases); Tom (3 a 5 atributos mais 1 a 2 tons que nunca aparecem); Ritmo das frases; Padrões de gancho (3 a 5, com exemplo de cada amostra); Como eu abro; Como eu fecho (inclui CTA); Frases assinatura; Fora de cogitação (só o que as amostras evitam claramente); O que esta voz nunca faz (3 a 5 comportamentos específicos).
Tudo vem das amostras reais, sem enchimento. Se um padrão não existe, diga. Se as amostras se contradizem, registre a contradição. Não repita audiência e pilares do about-me.md.

## Passo 6. Entregar
Avise que os dois arquivos estão no projeto e que podem ser editados. Sugira os próximos passos: voz de newsletter, escrever um post, criar uma arte, avaliar um post, otimizar o perfil (cada um é uma skill separada).

## Regras
- Mostre conteúdo de amostra dentro de bloco de código simples, para preservar quebras de linha.
- Trabalhe só com o que há nas amostras; mínimo de 3.
- Português do Brasil, salvo se as amostras estiverem em outro idioma.
- Sem travessões em arquivos de saída nem em rascunhos.
- Não crie arquivo extra de voz: as ausências vivem dentro do voice.md.
