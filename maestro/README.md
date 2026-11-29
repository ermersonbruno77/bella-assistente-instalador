# Maestro (modulo OPCIONAL)

Divide um pedido grande em partes independentes, manda cada parte para um motor de IA de uma empresa
diferente (Claude/Anthropic, Codex/OpenAI, Gemini/Google), roda em paralelo e junta o resultado.
Serve para espalhar o trabalho entre cotas diferentes e para uma IA conferir a outra.

## Como cada motor e configurado (sempre com o login do PROPRIO usuario)

| Motor | Instalar | Autenticar | Variavel |
|---|---|---|---|
| Claude | ja vem com a Bella | login feito na instalacao | `MAESTRO_MODEL_CLAUDE` (opcional) |
| Codex | `npm i -g @openai/codex` | `codex login` (conta OpenAI do usuario) | `MAESTRO_MODEL_CODEX` (opcional) |
| Gemini | CLI de sua escolha | login do CLI com a conta Google do usuario | `GEMINI_CLI=<comando>`, `MAESTRO_MODEL_GEMINI` |

Nenhuma chave vem no repositorio. Rode os logins como o usuario do servico:
`sudo -iu $BELLA_USER codex login`.

## Uso (so quando o dono pedir)
```bash
python3 $BELLA_HOME/maestro/maestro.py "pedido completo e autossuficiente" [--motores claude,codex] [--arquivo apoio.sql]
python3 $BELLA_HOME/maestro/maestro.py --status
```
Demora de 2 a 20 minutos: rode em segundo plano. As IAs das partes nao veem a conversa, entao o pedido
precisa se explicar sozinho. Nunca envie segredo nem dado sensivel nos pedidos.
Desligar: `touch $BELLA_HOME/maestro-runs/DESLIGADO`.
