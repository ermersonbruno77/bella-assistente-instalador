---
name: impeccable
description: Metodo para projetar, criticar, auditar e refinar interfaces web (sites, landing pages, dashboards, componentes, formularios, onboarding). Cobre hierarquia visual, tipografia, cor, espaco, movimento, acessibilidade, responsividade, desempenho e copy de interface. Usar quando pedirem para desenhar, redesenhar, criticar, polir, simplificar ou reforcar uma tela.
---

# Design de interface: metodo resumido

Resumo do metodo em palavras proprias. A ferramenta de origem (com scripts, detector e modo ao vivo) e produto de terceiros sob licenca propria e nao vem neste pacote: aqui fica apenas o processo. Se precisar da ferramenta completa, instale-a pelos canais oficiais dela.

## Principios
- Entregar completo, com ponto de vista claro. Evitar o seguro e generico.
- O briefing manda: se o usuario fixou estetica, fonte ou paleta, respeitar mesmo que contrarie o seu gosto.
- Refinar preserva identidade, copy e comportamento; redesenhar substitui o visual mantendo conteudo e funcao. Nao misturar os dois.
- Verificar em passadas limitadas: construir tudo, inspecionar uma vez (desktop e celular juntos), corrigir tudo em lote, confirmar no maximo mais uma vez e parar.

## Antes de desenhar
1. Registrar contexto do produto num arquivo do projeto da pessoa (publico, tom, marca, restricoes) e, se ja existir codigo, extrair os tokens reais (cores, fontes, espacos) para um arquivo de design.
2. Definir o **modo** da superficie:
   - Persuadir (landing, campanha, preco): ganhar atencao e acao.
   - Operar (app, painel, admin): clareza, consistencia, escaneabilidade; marca nos detalhes.
   - Ler (docs, artigos): estrutura para compreender, leitura confortavel.
   - Experiencia (portfolio, galeria): o artefato lidera, a interface recua.
3. Escolher cena de uso (quem, onde, que luz) para decidir tema claro ou escuro, nao por categoria.

## Comandos (cada um e uma passada com foco)
- **shape**: planejar UX antes do codigo (tarefa, fluxo, estados, conteudo real).
- **critique**: revisao de UX com notas por heuristica (hierarquia, carga cognitiva, clareza, consistencia, feedback, erros, acessibilidade) e lista priorizada.
- **audit**: checagem tecnica medida, nota 0 a 4 em cinco eixos: acessibilidade, desempenho, tema/tokens, responsivo, anti-padroes. So documenta, nao corrige.
- **polish**: ultima passada antes de publicar (alinhamento, espacamento, estados, detalhes).
- **bolder / quieter**: amplificar o sem graca ou acalmar o agressivo.
- **distill**: tirar complexidade ate o essencial.
- **harden**: erros, textos longos, vazio, i18n, falhas de rede, casos de borda.
- **onboard**: primeira execucao, estados vazios, ativacao.
- **animate**: movimento com proposito (um momento autoral, nao efeito espalhado).
- **colorize / typeset / layout**: cor estrategica, hierarquia tipografica, ritmo e espaco.
- **delight / overdrive**: personalidade e efeitos ambiciosos, so quando o briefing pede.
- **clarify**: rotulos, mensagens de erro e copy de interface.
- **adapt**: outros tamanhos e dispositivos (touch, teclado, telas pequenas).
- **optimize**: carregamento, imagens, animacoes caras, re-render.
- **extract**: puxar tokens e componentes reutilizaveis para um sistema de design.

## Piso de qualidade (verificar no resultado, nao so na intencao)
- Contraste: texto corpo >= 4.5:1, texto grande >= 3:1; em fundo colorido, texto secundario tingido do mesmo matiz, nunca cinza puro.
- Espaco: grupos justos, separacao generosa, mais espaco acima do titulo que abaixo.
- Tipografia: medida de leitura 65 a 75 caracteres, escala com degraus visiveis, titulos balanceados, testar copy real em todos os breakpoints.
- Profundidade: sombras com deslocamento e desfoque suaves; halo colorido sem deslocamento e enfeite.
- Movimento: curva de saida exponencial, partindo de um estado ja visivel; respeitar `prefers-reduced-motion` com alternativa que preserve a mudanca de estado.
- Estados: hover, foco por teclado, desabilitado, carregando, erro, vazio.
- Superficies do navegador tambem fazem parte: selecao de texto, cursor, barras de rolagem, anel de foco, numerais tabulares.
- Copy: controles nomeiam a acao; erros dizem o problema e como sair dele.
- Cobertura: todo requisito do briefing presente e encontravel em segundos.

## Evitar por padrao (so com briefing que justifique)
Cartoes iguais de icone+titulo+texto como estrutura da pagina; cartao dentro de cartao; bloco de metrica grande como template de hero; rotulo pequeno acima de todo titulo; numeracao de secao sem funcao; modal para tarefa que nao precisa interromper; texto com gradiente; vidro/desfoque como decoracao; borda lateral colorida grossa em cartoes; sombra dura deslocada fora de estetica brutalista; fonte monoespacada como fantasia de "tecnico"; emoji no lugar de icones (usar um conjunto consistente de SVG); mascaras geometricas imitando contorno organico.

## Fluxo de trabalho
1. Ler contexto e inspecionar o que existe.
2. Escolher modo, direcao visual e referencias antes de abrir o editor.
3. Construir completo com conteudo real.
4. Uma rodada de inspecao em lote (desktop + celular), corrigir tudo de uma vez.
5. Auditar (a11y, desempenho, responsivo) e entregar com a lista do que ficou de fora.
