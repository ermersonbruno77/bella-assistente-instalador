---
name: criar-subagente
description: Cria um subagente novo do Claude Code (arquivo .claude/agents/<nome>.md) com função, ferramentas restritas e método próprios. Usar quando {{NOME_DONO}} disser "cria um agente para X", "preciso de um especialista em Y" ou quando a mesma tarefa se repetir duas vezes e merecer um dono fixo.
---

# Criar subagente

## 1. Decidir se precisa mesmo
- Já existe agente que cobre? Listar `ls .claude/agents/*.md`. Se cobre 80%, ampliar a ficha dele em vez de criar outro.
- A tarefa repete? Se aconteceu uma vez só, faça direto (cada subagente nasce sem cache e custa mais).

## 2. Escrever a ficha
Arquivo `.claude/agents/<nome>.md`:
```markdown
---
name: <nome-em-minusculas-com-hifen>
description: <função em uma frase>. Acionar quando: '<frases reais que {{NOME_DONO}} diria>'.
tools: [Read, Write, Edit, Bash, Grep, Glob]   # só o necessário; analista não precisa de Edit
model: sonnet
---
Você é <nome>, <função> da equipe de {{NOME_DONO}}.
## Missão          (1 a 3 linhas)
## Método          (passos numerados, o que fazer e em que ordem)
## O que nunca faz (limites, ações que exigem aprovação)
## Entrega         (formato curto do resultado; devolve a {{NOME_ASSISTENTE}}, nunca fala direto com {{NOME_DONO}})
```
Regras da ficha: curta (menos de 10 KB; ficha que só cresce vira custo fixo em toda chamada); método concreto, não adjetivo; sem fato pessoal de {{NOME_DONO}} (isso vive em `knowledge/user/USER.md`, que o agente lê quando precisa); sem segredo.

## 3. Ferramentas
Dar o mínimo. Pesquisa: Read, WebFetch, WebSearch. Código: Read, Write, Edit, Bash, Grep, Glob. Só leitura de dados: Read, Bash, Grep. Quem não deve alterar nada não recebe Write/Edit.

## 4. Testar
Chamar o agente com uma tarefa pequena e real. Conferir se respeitou os limites e se o formato de entrega saiu certo. Ajustar a ficha e testar de novo.

## 5. Registrar
Anotar o agente novo em `memory/decisions.md` (data, motivo) e, ao delegar, registrar com `tools/agente_log.py inicio`.
