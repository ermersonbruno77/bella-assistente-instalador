---
name: remotion-best-practices
description: Resumo de boas praticas para criar video programatico com Remotion (React): composicoes, animacao por frame, sequenciamento, audio, legendas, fontes, transicoes e render. Usar sempre que o trabalho envolver codigo Remotion.
metadata:
  tags: remotion, video, react, animacao, composicao
---

# Remotion: boas praticas (resumo do metodo)

Resumo em palavras proprias. Para detalhes e API atual, consulte a documentacao oficial do Remotion do seu projeto instalado.

## Quando usar
Sempre que for escrever ou revisar codigo Remotion. Dependencias ficam no projeto da pessoa; chaves de servicos externos (voz, mapas) entram por variavel de ambiente vazia: `ELEVENLABS_API_KEY=` e `MAPBOX_ACCESS_KEY=` (preencher; nunca commitar).

## Regras de ouro
1. **Tudo e funcao do frame.** Use `useCurrentFrame()` e `useVideoConfig()` (fps, largura, altura, duracao). Nada de `setTimeout`, CSS transition/animation nem bibliotecas que animam por tempo real: o render pega frame a frame e vai tremer ou nao aparecer.
2. **Tempo em segundos x fps.** Escreva duracoes como `segundos * fps`, nunca numero magico de frames.
3. **Interpolacao.** `interpolate(frame, [in, out], [de, para], {extrapolateLeft:'clamp', extrapolateRight:'clamp'})` para curvas lineares ou com `easing`. `spring({frame, fps, config})` para entrada com fisica (amortecimento alto = sem quique; baixo = elastico). Sempre limite (clamp) para nao passar do valor final.
4. **Composicoes.** Registre cada video em `<Composition id width height fps durationInFrames component defaultProps/>`. Use `<Still>` para imagem unica e `<Folder>` para organizar. `calculateMetadata` define duracao, dimensoes e props dinamicamente (ex.: duracao igual ao audio carregado).
5. **Parametrizacao.** Declare um schema Zod nas props para editar valores no estudio e renderizar variacoes por JSON.
6. **Sequenciamento.** `<Sequence from durationInFrames>` atrasa e limita um trecho (dentro dele o frame recomeca em 0). `<Series>` encadeia cenas sem calcular offsets. `layout="none"` quando nao quiser o wrapper absoluto. Para cortar inicio/fim de uma animacao, use Sequence com `from` negativo ou limite de duracao.
7. **Transicoes entre cenas.** Pacote de transicoes (`TransitionSeries` com fade, slide, wipe, flip). A duracao da transicao se sobrepoe as cenas: subtraia-a do total.
8. **Midia.** Importe com `staticFile()` (pasta `public/`) ou URL. Use os componentes do Remotion (`<Img>`, `<Video>`/`<OffthreadVideo>`, `<Audio>`, `<Gif>`) e nao as tags HTML puras, para o render esperar o carregamento. Trim com `trimBefore`/`trimAfter`, volume como funcao do frame (fade), `playbackRate` para velocidade.
9. **Fontes.** Carregue com o pacote de fontes (Google Fonts ou `loadFont` local) e aguarde o carregamento antes de medir texto.
10. **Medir texto e caixa.** Para ajustar texto a um container ou checar estouro, meca antes de renderizar (utilitarios de medicao de texto) em vez de chutar tamanho de fonte. Meca elementos DOM considerando a escala do estudio.
11. **Texto animado.** Maquina de escrever: corte a string por frame. Destaque de palavra: anime fundo/cor palavra a palavra com delay por indice.
12. **Legendas.** Fluxo: transcrever o audio (modelo local tipo Whisper) -> lista de palavras com tempo -> agrupar em paginas curtas -> mostrar a pagina ativa pelo tempo atual com destaque na palavra falada. Tambem aceita importar `.srt`. Formato vertical: no maximo 2 linhas, fonte grande, margem segura inferior.
13. **Audio.** Visualizacao (barras, onda, reacao a grave) via analise de espectro por frame. Duracao de audio/video: ler metadados com a biblioteca de midia (Mediabunny). Verifique antes se o navegador decodifica o codec. Extrair quadros: por timestamp, tambem pela mesma biblioteca.
14. **Voz sintetica.** Gere o audio fora (servico de TTS com chave em variavel de ambiente), salve em `public/`, e use `calculateMetadata` para ajustar a duracao ao audio.
15. **Graficos e dados.** Barras, pizza e linhas feitos em SVG/divs animados por frame; sem biblioteca que anime por conta propria. Mapas: biblioteca de mapas com camera animada por frame.
16. **3D.** Three.js/React Three Fiber dentro de `<ThreeCanvas>` com a camera e animacoes ligadas ao frame.
17. **Lottie e GIF.** Use os componentes proprios, sincronizados com a linha do tempo.
18. **Efeitos.** Vazamento de luz (light leaks) como overlay com blend.
19. **Video com transparencia.** Render em codec com alpha (ProRes 4444 ou WebM VP8/VP9) com fundo transparente.
20. **Tailwind.** Funciona; evite as classes de animacao/transicao do Tailwind (mesma regra 1).
21. **FFmpeg.** Para cortar video, detectar silencio e converter, use ffmpeg fora do React e traga o resultado como asset.

## Render
`npx remotion render <id> out/video.mp4` (CLI) ou renderizacao programatica. Checar um still antes (`npx remotion still`) e so entao o video completo. Concorrencia alta pode estourar memoria: ajuste `--concurrency`.

## Checklist antes de entregar
- Nenhuma animacao fora de `useCurrentFrame`.
- Duracao total bate com audio e cenas; sem frames pretos no fim.
- Fontes e midia carregadas antes do primeiro frame.
- Texto cabe no formato (ex.: 1080x1920) e fica dentro da area segura.
- Rendeu um still de cada cena e o video final foi assistido.
