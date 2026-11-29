# Coleta, curadoria e APIs

## Nicho
Config do nicho (objeto flexivel): palavras-chave, palavras negativas, perfis e hashtags de referencia, idioma e regiao, oferta e palavra-chave de CTA da conta.

## Camada 1: noticias (barata e estavel)
Cron varre busca de noticias por RSS (consulta com as palavras-chave, idioma/regiao) + feeds fixados pelo usuario + APIs contratadas. Normalizar tudo para um formato unico: titulo, resumo, link, data, fonte, midia. Dedupe por hash do titulo normalizado (minusculo, sem acento, sem pontuacao). Palavra negativa corta item sem gastar modelo.

## Camada 2: sinal social
API paga por requisicao (fracao de centavo de dolar por chamada). Endpoints tipicos: perfil por usuario, midias de um perfil, midias top/recentes por hashtag, clips/reels. Boas praticas: cache agressivo (id de perfil e contadores por 24 h ou mais; descoberta por hashtag por algumas horas), nunca chamar em loop, filtrar por visualizacoes antes de baixar, baixar so o vencedor.

## Transcricao
Extrair so o audio (mono, 16 kHz, MP3 leve; limite de ~25 MB), transcrever e usar o texto apenas para calibrar vocabulario e ritmo, nunca para copiar frase.

## Curadoria com modelo de linguagem
Pontuar cada item por frescor, aderencia ao nicho da conta e engajamento; devolver JSON (nota, motivo, angulo sugerido). Rankear e filtrar por conta, respeitando temas bloqueados. Fila de producao com status (curado, gerando, rascunho, aprovado, exportado).

## Cadencia e custo
Dois ciclos por dia (manha e tarde) bastam. A camada 1 so custa o modelo da curadoria (centavos por dia por conta); o dinheiro sai na camada 2 e na transcricao. Regra de ouro: filtrar barato antes de qualquer chamada paga.

## Fontes de noticia
RSS gratuito de busca de noticias, feeds por nicho, API freemium de noticias. Sempre guardar o link original: todo artigo precisa linkar a fonte.

## Chamadas de modelo
- Texto com saida estruturada (JSON validado por esquema).
- Imagem: dois motores intercambiaveis atras de uma camada comum; erro 429 de cota e recorrente: retry com espera crescente e fallback para o outro motor.
- Registrar em tabela de uso: provedor, operacao, tokens, custo, job e conta.
