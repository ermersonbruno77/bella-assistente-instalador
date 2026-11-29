---
name: landing-funil
description: Monta paginas de funil (captura, VSL, carta de vendas, upsell, downsell, obrigado, pagina de aula) no layout editorial "jornal tech" bege com acento coral, com tema claro e tema escuro. Traz design system em tokens, componentes com snippets, passo a passo e regra de quando usar cada tema. Use quando {{NOME_DONO}} pedir uma pagina nova de funil ou "no layout editorial".
---

# Landing de funil, layout editorial (bege + coral + tinta)

Tarefa de codigo: {{NOME_ASSISTENTE}} delega a um agente de desenvolvimento, que monta a pagina, valida e devolve para {{NOME_ASSISTENTE}} entregar a {{NOME_DONO}}. Texto das paginas em portugues do Brasil, sem travessoes.

## Feeling do layout
Editorial impresso encontrando tecnologia: papel bege quente, acento coral, texto quase preto, serifa italica so em detalhes, mono nas etiquetas. Ingredientes: brilhos quentes discretos nos cantos; faixa de metadados no topo (estilo cabecalho de jornal, com selo "AO VIVO" pulsando); trilhos verticais laterais com texto rotacionado (somem abaixo de 1280 px); numeral romano e estrela nas regras de secao; botoes em pilula; cartoes com sombra longa e suave; hover sutil (`translateY(-2px)`); entrada animada `.reveal`. Teste de identidade: bege + coral + serifa italica nos detalhes + mono nas etiquetas = certo; gradiente roxo, fonte generica solta, cartao com borda lateral colorida = errado.

## Tokens (CSS em `reference/base.css`)
Fontes (carregar antes do CSS): Inter Tight (titulos, botoes, etiquetas), Inter (corpo), Playfair Display italico (marca, numeros de cartao, enfases; nunca em corpo), JetBrains Mono (etiquetas, chips, legendas; nunca em texto corrido).
Tema claro: `--paper #efe7d2`, `--paper-warm #ece4cf`, `--paper-dark #ddd2b6`, `--bone #f7f1de` (cartoes e campos), `--ink #15140f` (texto), `--ink-soft #2a2620`, `--ink-mute #5a5448`, `--ink-faint #8b8676`, `--coral #ed6f5c` (acento: CTA, links, destaques), `--coral-soft #f08e7c`, `--mustard #e9b94a` (pontual), `--olive #6e7448` ("concluido"), `--line rgba(21,20,15,.14)`, `--container 1360px`.
Tema escuro (`<body class="theme-dark">`): e a inversao das mesmas variaveis (fundo `#15140f`, texto `#efe7d2`, bordas claras, `--panel #26221b` para paineis de destaque que ja eram escuros no claro); os acentos nao mudam. Assim o mesmo componente funciona nos dois temas.
Escala: h1 `clamp(28px,3.3vw,46px)` peso 800; h2 `clamp(26px,2.7vw,40px)`; subtitulo `clamp(20px,2vw,30px)`; lead 16,5 px; etiqueta 11 px em caixa alta com espacamento .22em. Espacos: secao 130 px (90 compacta, 80 no mobile); raios 18 px (cartao), 22 a 24 px (painel), 999 px (botao), 10 a 12 px (campo); sombra de cartao `0 30px 60px -30px rgba(21,20,15,.15)`.

## Componentes (modelo em `reference/exemplo-pagina-clara-captura.html`)
1. **Esqueleto**: `.wrap` > trilhos + (opcional) metastrip + topbar + `main` com secoes + `footer`.
2. **Navbar**: marca com glifo serifado coral (`.brand .o`) e titulo curto da pagina; variante de documento com `.metastrip` acima.
3. **Eyebrow e regra de secao**: etiqueta coral com tracinho; `.sec-rule` com estrela/numeral a esquerda, texto central e volume a direita.
4. **Barra de oferta com contador** (upsell): topbar vira barra de urgencia com ponto pulsante e tempo restante.
5. **Hero de captura empilhado** (`.topo-stack`): titulo, video, subtitulo, formulario (`.form-card`).
6. **Player de VSL 9:16** (`.vstage`): video mudo com autoplay + botao grande "ativar o som" que desmuta, reinicia e some.
7. **Cartoes** `.card` em `.grid-3` (numero serifado, etiqueta, titulo, texto, seta que vira coral no hover).
8. **Accordion por fase** com `<details>`/`<summary>` nativo (sem JS), chevron que gira, status `done`/`wip`, texto-resumo visivel so fechado.
9. **Oferta**: `.pricecard` (esquerda bege com lista de inclusos, direita escura com preco `.bignum` e botao); comparativo `.vs` (ruim, "vs", bom); garantia `.guarantee` (caixa coral tracejada); `.faq` com `<details>`.
10. **CTA final** `.finalcta` (painel escuro com brilho coral) e **rodape** com `.megaword` gigante e linha de creditos.
11. Outros blocos que podem ser criados sobre as mesmas variaveis: kanban, passos numerados, carta longa, modal, bloco de codigo copiavel, moldura de infografico.

## Passo a passo
1. Definir tipo e tema: captura, VSL, carta e aula = claro; upsell, downsell e obrigado = escuro.
2. Criar a pasta da pagina com uma COPIA de `reference/base.css`. Nao editar um CSS compartilhado em producao por causa de uma pagina so; ajustes pontuais vao num `<style>` escopado na propria pagina.
3. Copiar o modelo HTML, trocar titulo e meta.
4. Garantir no `<head>` as fontes e o `base.css`, nessa ordem.
5. Empilhar os componentes (navbar, hero, secoes, CTA final, rodape) trocando so o texto; cores sempre por variavel, nunca hexadecimal solto; variacao pontual por `style` curto inline.
6. Colocar `.reveal` nos blocos animados e o script de IntersectionObserver no fim do `body` (sem ele, blocos `.reveal` ficam invisiveis).
7. Para video, usar o JS de autoplay mudo e desmutar do modelo; accordion nao precisa de JS.
8. Mobile: o CSS ja colapsa grades e reduz espacos; so usar as classes existentes.
9. Enquanto nao houver link de pagamento: `class="btn btn-checkout" data-checkout="pendente" onclick="return false;"` e a legenda "Checkout em breve"; trocar pelo link real depois.
10. Validar: captura de tela desktop e mobile, fontes carregando, coral nos CTAs, `.reveal` aparecendo, e no tema escuro conferir que os paineis de destaque nao ficaram claros. Publicar em hospedagem estatica.

## Quando usar cada tema
| Etapa | Tema | Motivo |
|---|---|---|
| Captura | claro | primeiro contato, leve e convidativo |
| VSL e carta | claro | tom de conteudo, nao de promocao agressiva |
| Pagina de aula | claro | leitura longa |
| Upsell, downsell, obrigado | escuro | marca a virada "voce ja comprou": foco e urgencia sem trocar a identidade |
Regra curta: antes da compra, claro; depois da compra, escuro. Nunca trocar de tema no meio da mesma pagina.

## Anti-padroes
Nao inventar paleta; nao trocar fontes; nao usar serifa em paragrafo nem mono em texto corrido; nao recriar componente que ja tem classe; nao esquecer `.reveal` + script; nao cortar o brilho de fundo nem os trilhos; nao usar travessao; nao usar emoji fora da identidade.

## Arquivos
`reference/base.css` (tokens e componentes, tema claro e escuro) e `reference/exemplo-pagina-clara-captura.html` (modelo com hero, formulario, cartoes, CTA final, rodape, reveal e player).
