---
name: viral-roteiro
description: Acha vídeos que viralizaram num nicho (YouTube, TikTok, Instagram), ranqueia, transcreve os melhores e adapta só a ESTRUTURA do roteiro com o conteúdo de {{NOME_DONO}}. Use quando {{NOME_DONO}} pedir "analisa vídeo viral", "o que viralizou no meu nicho", "copia a estrutura desse reel", "roteiro igual a esse" ou "pesquisa de virais". Usa ferramentas locais gratuitas (yt-dlp, ffmpeg, transcrição local); a interpretação do roteiro é feita por {{NOME_ASSISTENTE}}.
---

# viral-roteiro

Método para engenharia reversa de vídeo curto que performou bem. Ferramentas sugeridas (todas opcionais e gratuitas): `yt-dlp` para baixar, `ffmpeg` para extrair quadros e áudio, um Whisper local para transcrever. Guarde os dados em `workspace/viral/<nicho>/`. O modelo de interpretação está em `reference.md`.

## Fluxo

1. **Descobrir.** Montar uma lista de candidatos do nicho: busca no YouTube, perfis conhecidos do TikTok, busca na web por reels. Guardar em `candidatos.json` (plataforma, url, autor, métrica, data). Se a plataforma limitar o acesso (erro 429 ou pedido de login), parar e não insistir.
2. **Ranquear.** Cada plataforma tem a sua métrica (YouTube e TikTok: visualizações; Instagram: curtidas + comentários). **Nunca comparar número entre plataformas**; sempre dizer qual métrica foi usada. Limpar o que não é do nicho e ranquear de novo.
3. **Analisar** um vídeo por vez: baixar, transcrever com tempos, extrair cerca de 10 quadros espaçados (montar um painel com o tempo em cada), apagar o vídeo depois.
4. **Interpretar** ({{NOME_ASSISTENTE}}): ler a transcrição e olhar o painel de quadros; preencher o modelo do `reference.md` (gancho 0 a 3 s, desenvolvimento, prova, chamada final, tempos, por que prende, formato visual). Transcrição automática erra palavra; o quadro confirma. Sem fala real, o "áudio" pode ser alucinação.
5. **Adaptar.** Escrever o roteiro de {{NOME_DONO}} (30 a 45 s) copiando só estrutura, ritmo e formato.
6. **Entregar** a {{NOME_DONO}}. Nada é publicado pela assistente.

## Regras de conteúdo (valem para todo roteiro adaptado)

- Copiar estrutura, mecanismo do gancho (não a frase), ritmo e formato. **Reescrever com palavras e conteúdo próprios.** Nunca palavra por palavra, nem voz, rosto ou marca de outra pessoa.
- **Dado factual exige fonte**: preço, prazo, data, resultado. Só entra número que conste em documento de {{NOME_DONO}} (arquivos do projeto). Sem fonte, não escrever o número.
- **Nada de depoimento, aprovado, cliente ou número de resultado inventado.** Só prova que {{NOME_DONO}} realmente tem.
- Sem travessão, português do Brasil, tom de {{NOME_DONO}}. Humor ofensivo e xingamento do original não passam para o roteiro.
- Passar o roteiro por uma crítica rápida (clareza, fonte de cada dado, tom) antes de entregar.

## Limites a conhecer

- YouTube: a busca e as visualizações costumam funcionar, mas o download pode exigir login ("confirme que não é um robô"). Não usar cookie nem conta pessoal; nesse caso o vídeo entra no ranking e não na análise.
- TikTok: perfil e vídeo avulso funcionam com ferramentas de download; busca por hashtag costuma falhar, então a descoberta depende de uma lista de perfis-semente.
- Instagram: reel avulso traz curtidas, comentários e data; listar perfil exige login, então não fazer. Descoberta por busca na web traz poucos reels.
- Processar um vídeo por vez; o computador não precisa ser potente.

## Ligações

- Depois do roteiro, o pacote de cenas e prompts para geração do vídeo fica com a skill de vídeo de anúncio, se instalada.
- A skill `reels-scripting` faz algo parecido mas usa serviços pagos (coleta e análise por IA); use esta aqui quando quiser custo zero.
