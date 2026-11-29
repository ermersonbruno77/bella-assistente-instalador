---
name: landing-pages
description: Monta landing page em HTML estático em minutos, com um de vários estilos visuais (editorial, minimalista, escuro, vidro, brutalista...). Usar quando {{NOME_DONO}} pedir "faz uma página de captura/vendas/evento", "monta um site simples" ou "landing page para X". Tarefa de código: delegar ao paulo-dev, que valida com a sofia-qa antes da entrega.
---

# Landing pages

## Antes de começar, perguntar (uma vez, junto)
1. Objetivo único da página (capturar contato, vender, inscrever em evento).
2. Oferta em uma frase e o que a pessoa ganha.
3. Ação principal (link de checkout, formulário, WhatsApp, agenda) e o texto do botão.
4. Prova que existe de verdade (número, depoimento autorizado, logotipo de cliente). Sem prova real, a página fica sem seção de prova.
5. Estilo preferido, ou escolher entre 3 opções mostrando uma prévia.

## Estrutura padrão
Topo com promessa e botão; problema; solução em 3 blocos; prova; oferta com preço ou condição; perguntas frequentes; botão final; rodapé com contato e política de privacidade (obrigatória se coletar dados).

## Técnica
- Um único `index.html` com CSS embutido, sem dependência de build. Responsivo (testar 390 px e 1366 px).
- Fonte do sistema ou Google Fonts; imagens otimizadas (< 200 KB cada).
- Acessibilidade mínima: contraste, `alt` nas imagens, foco visível nos botões.
- Rastreamento (pixel, analytics) só se {{NOME_DONO}} fornecer os IDs. Nunca colocar chave ou token no HTML.
- Salvar em `workspace/sites/<nome>/`. Pré-visualizar com `browser.py screenshot` em celular e desktop e olhar a imagem antes de mostrar.

## Publicação (só com pedido explícito de {{NOME_DONO}})
Hospedagem estática (Vercel, Netlify, GitHub Pages ou o servidor dele). Credenciais de deploy ficam no `.env` do servidor, nunca no repositório da página. Conferir a URL final logada como visitante: resposta 200 não prova que a página certa subiu.
