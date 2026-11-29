---
name: manual-saas-noticias
description: Manual condensado para construir e operar um mini SaaS de "fabrica de conteudo" que parte de noticias reais e gera artigo, carrossel de Instagram (1080x1350) e roteiro de video em 5 atos, com curadoria por nicho, fila, plataforma web de revisao e deploy. Use quando {{NOME_DONO}} pedir para montar ou operar um pipeline noticia-para-post.
---

# Mini SaaS de noticias para conteudo

Versao condensada, em palavras proprias. Arquivos desta pasta:

- `mapa-mestre.md` : visao do produto, arquitetura, fases de construcao e decisoes-chave (ler primeiro).
- `coleta-e-apis.md` : fontes de noticia, sinal social, curadoria, APIs, custos.
- `motores-de-geracao.md` : roteiro de 5 atos, carrossel e artigo (regras, validacoes).
- `plataforma-e-deploy.md` : stack, modelo de dados, multi-tenant, filas, crons, deploy.

Como usar: ler `mapa-mestre.md`, identificar a etapa pedida por {{NOME_DONO}} e abrir so o arquivo correspondente. Pedir a {{NOME_DONO}} as chaves quando o passo exigir; nunca escrever chave em arquivo versionado.

Variaveis de ambiente (todas vazias, preencher fora do repositorio):
```
SOCIAL_API_KEY=       # API de dados do Instagram; preencher; nunca commitar
LLM_API_KEY=          # texto e transcricao; preencher; nunca commitar
IMAGE_API_KEY=        # geracao de imagem; preencher; nunca commitar
STORAGE_KEY=          # armazenamento de objetos; preencher; nunca commitar
```
Vertical dos exemplos: jardinagem urbana (exemplo, inventada).
