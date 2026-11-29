# Mapa mestre

## Produto
Fabrica de conteudo: o usuario escolhe um nicho; o sistema coleta o que acontece nele (noticias de fontes RSS/API e sinal de reels em alta), cura por relevancia e gera tres pecas ancoradas em fato com fonte: artigo (800 a 1500 palavras), carrossel 1080x1350 com imagens de IA e roteiro de video em 5 atos. Tudo cai numa plataforma web onde a pessoa revisa, edita, aprova e baixa. Publico: criadores, infoprodutores e pequenas agencias sem equipe de redacao. Dor atacada: a pagina em branco diaria. O humano so faz curadoria final.

## Fluxo
```
cron por nicho -> fontes (RSS/API + sinal social) -> fila de ingestao
-> normalizacao + dedupe -> scoring + filtro por conta
-> (transcricao so de reel de referencia que vale dissecar)
-> banco (status "pronto para gerar") -> 3 motores (artigo, carrossel, roteiro)
-> rascunhos no banco -> API -> tela de revisao -> download/agendamento
```
A fila existe mesmo com pouco volume: isola falhas e permite reprocessar.

## Fases
1. **MVP** (uma conta, um nicho): cron, uma fonte de noticia, dedupe, scoring simples, motores de artigo e roteiro (so texto), tela de revisao enxuta.
2. **v1**: motor de carrossel com imagem, transcricao de referencias, multi-tenant real, edicao rica, export, scoring calibrado por conta.
3. **Escala**: agendamento/postagem automatica, alertas de custo e falha, cache e escolha de motor por custo, retry e fila de mensagens mortas, onboarding autoatendido, limites por plano.

## Decisoes-chave
| Decisao | Padrao | Quando muda |
|---|---|---|
| Motor de imagem | provedor A | provedor B se o dono preferir o estilo, ou se custo/limite estourar |
| Transcricao de audio | sob demanda, so na curadoria | nunca para todo item |
| Busca de noticia | cron por nicho | sob demanda so por pedido do dono |
| Geracao das 3 pecas | cron apos curadoria | sob demanda ao regerar |
| Isolamento | multi-tenant por conta | mono-tenant so no MVP interno |
