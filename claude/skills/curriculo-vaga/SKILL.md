---
name: curriculo-vaga
description: >
  Currículo sob medida para uma vaga específica e conferência de leitura por robô
  de triagem (ATS). Use quando {{NOME_DONO}} colar uma descrição de vaga e pedir currículo
  adaptado, PDF de currículo, checagem de palavra-chave da vaga contra o currículo,
  ou conferência de que o currículo é lido por sistema de triagem. NÃO serve para
  procurar vaga, varrer portal, se candidatar nem enviar nada.
license: MIT
---

# Currículo sob medida + conferência ATS

## Limite desta skill (ler antes de agir)

Esta skill só prepara documento. Nunca sugerir, preparar ou executar candidatura automática, varredura de portal de vagas, envio de e-mail, follow-up com recrutador ou criação de conta em qualquer lugar. Se o pedido for nessa direção, parar e confirmar com {{NOME_DONO}}.

Duas funções, e só:

| pedido | função |
|---|---|
| "adapta meu currículo para essa vaga", "gera o PDF" | **A. Currículo sob medida** |
| "isso passa no robô?", "tem as palavras da vaga?" | **B. Conferência ATS** |

## Dado pessoal

O currículo-base é um arquivo do projeto (ex.: `cv.md`), criado e mantido por {{NOME_DONO}}. Se não existir, pedir que ele crie antes. Nunca inventar histórico, empresa, número ou data que não esteja nesse arquivo. Se falta informação, perguntar, nunca preencher.

## A. Currículo sob medida para uma vaga

1. Salvar a descrição da vaga em `workspace/vagas/<slug>.md`.
2. Extrair da vaga: requisitos obrigatórios, desejáveis, palavras-chave e senioridade. Cruzar com o `cv.md` e montar a lista de **lacunas** (requisito sem evidência no currículo).
3. **Dizer a {{NOME_DONO}} quais requisitos são lacuna ANTES de gerar.** Nunca cobrir lacuna inventando experiência; só reordenar e destacar o que é verdadeiro e relevante.
4. Escrever o currículo adaptado em markdown ou HTML simples: resumo de 3 a 4 linhas alinhado à vaga, experiências mais relevantes primeiro, cada item com contexto, ação e resultado, habilidades usando o mesmo vocabulário da vaga quando for verdade.
5. Conferir fatos: cada empresa, cargo, data e número do documento final precisa existir no `cv.md`.
6. Gerar o PDF a partir do HTML ou markdown (por exemplo com pandoc, LibreOffice em modo headless ou o Chrome em modo headless), em A4 para Brasil e Europa e Carta para EUA e Canadá.
7. Conferir o PDF com `pdftotext arquivo.pdf -`: se o texto não sai, o robô de triagem também não lê. Títulos de seção devem estar em português quando o currículo for em português.

## B. Conferência ATS

São duas coisas diferentes, e a segunda é a que vale:

1. **Cobertura de palavra-chave:** listar os termos da vaga (ferramentas, certificações, verbos de função) e marcar quais aparecem no currículo. É pista, não veredito: extração automática confunde termos compostos (ex.: separa nomes de ferramentas em duas palavras) e pega palavra que não é habilidade. Se nada foi classificado com confiança, ler a vaga na mão.
2. **Regras de formatação que fazem o robô conseguir ler:** coluna única, cabeçalhos padrão (Resumo, Experiência, Formação, Habilidades), sem texto dentro de imagem, sem informação crítica em cabeçalho ou rodapé de página, texto selecionável no PDF, sem tabela aninhada, sem palavra-chave escondida em fonte branca, fontes comuns.

Não existe simulador que diga "sua nota no ATS é X". Quem prometer isso está inventando.

## Nunca

- Rodar sozinho, por agendamento ou serviço. Só quando pedido.
- Enviar currículo, vaga ou dado pessoal para API ou site de terceiro sem {{NOME_DONO}} pedir.
- Criar conta, aceitar termo ou cadastrar {{NOME_DONO}} em qualquer lugar.
