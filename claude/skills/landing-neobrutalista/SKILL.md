---
name: landing-neobrutalista
description: Layout de landing neo-brutalista com fundo creme e um unico acento laranja ember, tipografia ousada em caixa alta, sombras solidas com offset, marquee e um infografico por secao. Traz tokens, componentes com snippets e passo a passo. Use quando {{NOME_DONO}} pedir uma landing, pagina de manifesto, estudo ou autoridade "neo-brutalista", "creme com laranja" ou densa com infografico por secao.
---

# Landing neo-brutalista (creme + ember)

Tarefa de codigo: {{NOME_ASSISTENTE}} delega a um agente de desenvolvimento, que segue esta skill, valida e devolve para {{NOME_ASSISTENTE}} entregar a {{NOME_DONO}}. Regra do texto gerado: portugues do Brasil, sem travessoes (use virgula, ponto ou parenteses).

## Quando usar
Landing ou site de conteudo, estudo, manifesto, pagina publica de autoridade. Nao usar para app interno (la vale UX funcional), nem para carrossel de rede social, nem para proposta comercial com abas.

## Tokens (copiar inteiros para o `:root`)
Cores (unico modo: claro): `--bg #faf5ec` fundo; `--bg-alt #f8f1e7` secoes alternadas; `--surface #ffffff` cartoes; `--fg #1b1714` texto e bordas; `--fg-muted #6c6253`; `--ember #ff5a1f` acento principal; `--ember-dk #b8380a` eyebrow e italico de enfase; `--ember-lt #ff8a3d` hover; `--line #e8dccb`; `--ink #160f0a`; `--lime #00bb7f` (so "fato"); `--danger #dc2626` (so erro/mito); `--gold #c98a00` (positivo pontual).
Sombras brutais, offset solido sem blur: `--shadow-brutal 5px 5px 0 0 var(--fg)`, `--shadow-brutal-lg 8px 8px 0 0 var(--fg)`, `--shadow-ember 6px 6px 0 0 var(--ember)`. Hover universal: o elemento desloca `translate(-2px,-2px)` ou `-3px` e a sombra cresce (5px para 8px), transicao 140 a 180 ms.
Tipografia: titulos Space Grotesk 700 em caixa alta, `letter-spacing:-.025em`, h1 `clamp(2.3rem,1.7rem + 6vw,6.2rem)` com `line-height:.97`; corpo DM Sans 400/500, `line-height:1.62`; rotulos, eyebrows, chips e numeros de legenda em Geist Mono, caixa alta, `letter-spacing` de .08 a .14em, tamanho .72 a .92rem. Carregar as fontes pelo servico de fontes de sua preferencia ou hospedar localmente.
Medidas: `--container 1180px`, `--pad-x clamp(1.25rem,5vw,3rem)`, `--sec-pad-y clamp(4.5rem,9vw,8.5rem)`; raio pequeno (4 a 8 px); borda padrao `2px solid var(--fg)` + sombra brutal; cada secao termina em `border-bottom:2px solid var(--fg)`; muito espaco em branco.
Animacoes: revelar no scroll (opacidade 0 para 1 e `translateY(26px)` para 0, via IntersectionObserver, classe `.reveal` ganha `.is-visible`, leve atraso por posicao); marquee opcional (faixa ember, `translateX(-50%)`, duas copias identicas do texto); respeitar `prefers-reduced-motion`.

## Componentes (HTML completo em `reference/index-exemplo.html`)
1. **Navbar fixa**: marca (glifo num quadrado ember + nome em duas linhas), navegacao numerada em mono, botao escuro com sombra ember, botao MENU no mobile. Fundo `rgba(250,245,236,.86)` + `backdrop-filter:blur(10px)` + borda inferior 2px.
2. **Hero**: eyebrow mono, titulo gigante em caixa alta com parte em `<span class="ember">`, subtitulo, citacao com barra ember a esquerda, estatisticas (numeros grandes), botao. Fundo: grade fina (dois `repeating-linear-gradient` com `--line`) + brilho radial ember sutil.
3. **Botao brutal** `.btn-brutal` (e `.big`): fundo ember, texto `--ink`, borda 2px, sombra dura; hover desloca e cresce a sombra.
4. **Marquee**: faixa ember com frases separadas por um glifo; duplicar o `<span>`.
5. **Secao texto + infografico**: `.sec-grid` em duas colunas; alternar `.section` e `.section.alt` e `.sec-grid` e `.sec-grid.reverse` para fazer zigue-zague; uma ideia por secao.
6. **Infografico**: `<figure class="infografico">` moldura branca, borda 2px, raio 8px, sombra grande, legenda mono; imagem com `loading="lazy"` e largura/altura definidas (proporcao 1536x1024).
7. **Chips**: padrao, `.danger` (riscos), `.gold` (positivos).
8. **Fechamento**: `.section.closing` com fundo escuro, grade de `blockquote` mono (uma `.big` em ember ocupando a linha toda), declaracao final, botao grande e linha de fonte/creditos.
9. **Rodape**: fundo `--ink`, glifo da marca e uma linha mono centralizada.

## Passo a passo
1. Criar uma pasta de trabalho sem acento no nome; copiar `reference/base.css` como `style.css`, `reference/base.js` como `script.js` e `reference/index-exemplo.html` como `index.html`.
2. Nao mexer no `style.css`, salvo para um componente novo; toda personalizacao fica no HTML.
3. Definir a estrutura: hero + N secoes texto/infografico (4 a 10) + fechamento + rodape.
4. Escrever o conteudo: titulo em caixa alta com parte ember, eyebrows numeradas (`// 01 · ROTULO`), `<em>` nas frases-chave, estatisticas, chips, citacoes finais; preencher `<title>`, description e tags de compartilhamento.
5. Gerar um infografico por secao (1536x1024), salvos como `infografico-N.png`. Se o gerador errar acento ou inserir travessao dentro da imagem, sobrepor o texto por HTML.
6. Conferir o checklist e abrir localmente; publicar em hospedagem estatica com repositorio privado e dominio proprio (ex.: `seudominio.com`, exemplo).

## Checklist antes de entregar
- [ ] Fontes carregando (titulo, mono, corpo)
- [ ] Um unico acento (ember); lime, gold e danger so com significado
- [ ] Sombras duras sem blur em cartoes, botoes, chips e infograficos
- [ ] Reveal funcionando e marquee correndo
- [ ] Zigue-zague de fundo e de lado do infografico
- [ ] Todas as imagens carregando
- [ ] Zero travessao no HTML
- [ ] Responsivo (nav vira MENU, grade colapsa em 1 coluna)
- [ ] Title, description e tags de compartilhamento preenchidos

## Anti-padroes
Nao alterar tokens nem sombras; nao trocar as fontes; nao usar sombra com blur; nao arredondar muito (acima de 8 px); nao usar gradiente agressivo (so a grade e o brilho do hero); nao competir duas cores de destaque; nao inventar grafico sem funcao (infografico e imagem gerada, um por secao, com proposito); nao trabalhar em pasta com acento no caminho.

## Arquivos
`reference/base.css` (CSS completo), `reference/base.js` (reveal e menu mobile), `reference/index-exemplo.html` (modelo com todos os componentes).
