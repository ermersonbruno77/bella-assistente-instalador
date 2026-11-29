# MCPs opcionais (Meta Ads, Hotmart, Vercel)

MCP (Model Context Protocol) liga o Claude Code a serviços externos. Nenhum é necessário para a Bella funcionar. **Este repositório não traz token nenhum**: cada conexão é feita por você, com a sua conta, e o Claude Code guarda a credencial no próprio servidor (usuário do serviço), não neste repositório.

Execute sempre como o usuário do serviço (troque `$BELLA_USER`):

```bash
sudo -iu $BELLA_USER
cd $BELLA_HOME
claude mcp list                       # ver o que já está ligado
```

## Como adicionar (modelo geral)

```bash
# servidor remoto com login OAuth no navegador
claude mcp add --transport http <nome> <URL_DO_MCP> --scope project
# depois, dentro do Claude Code, rode /mcp e siga "Authenticate": ele mostra um link; abra, entre na conta, volte.
```
`--scope project` grava em `$BELLA_HOME/.mcp.json` (sem segredo; o token do OAuth fica fora do arquivo). Confira com `cat .mcp.json` que não há chave escrita; se houver, remova e use variável de ambiente no `.env` do servidor.

## Meta Ads (anúncios do Facebook/Instagram)

1. Use o conector oficial da Meta (documentação "Meta Ads MCP" no portal de desenvolvedores da Meta) e adicione com o comando acima.
2. Autentique pela conta que administra a conta de anúncios.
3. **Regra de segurança recomendada:** a assistente só **lê** métricas; criar, ativar, pausar ou mudar orçamento exige aprovação sua em cada ação (já está no `CLAUDE.md`). Se quiser garantir, no agente de marketing deixe só as ferramentas de leitura do MCP na lista `tools` da ficha.
4. Para conceder acesso a ferramentas do MCP a um agente, acrescente os nomes `mcp__<servidor>__<ferramenta>` à lista `tools` da ficha em `.claude/agents/<agente>.md`.

## Hotmart (vendas de produtos digitais)

1. Gere as credenciais da API na área de desenvolvedor da sua conta Hotmart (Ferramentas > Credenciais de API).
2. Adicione o MCP da Hotmart conforme a documentação da plataforma e autentique com a sua conta.
3. Para consultas de vendas, assinaturas e alunos, prefira ferramentas de **leitura**. Reembolso, cancelamento e reativação são ações com efeito financeiro: sempre com aprovação sua.

## Vercel (publicar sites)

1. `claude mcp add --transport http vercel https://mcp.vercel.com --scope project` e autentique com `/mcp`.
2. Útil para a skill `landing-pages` (publicar a página estática).
3. Publicar em produção, comprar domínio ou mexer em DNS exige aprovação sua.

## Boas práticas

- Um MCP por necessidade real; cada um aumenta a superfície de risco e o contexto.
- Nunca cole token de MCP no chat nem em arquivo versionado.
- Para remover: `claude mcp remove <nome>`.
