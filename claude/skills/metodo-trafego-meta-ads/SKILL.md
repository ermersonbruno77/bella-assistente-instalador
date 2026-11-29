---
name: metodo-trafego-meta-ads
description: Gestão de tráfego pago no Facebook e Instagram (Meta Ads) pelo conector MCP oficial da Meta. {{NOME_ASSISTENTE}} cria, gerencia e analisa campanhas direto pelo conector, autenticado pela própria Meta, sem chave de API. Use quando {{NOME_DONO}} pedir para subir, ajustar ou analisar campanha, montar público, criar criativo, ler métricas ou conectar a conta de anúncios. Passo a passo em reference.md.
---

# Tráfego pago: Meta Ads pelo MCP oficial da Meta

Esta skill faz {{NOME_ASSISTENTE}} operar como gestora de tráfego pelo conector oficial da Meta (MCP de anúncios), com conexão autenticada pela própria Meta. Conhecimento operacional completo em `reference.md`. Para estratégia, oferta, criativo e leitura de métricas, use junto a skill `marketing-completo`.

## O que faz
Cuida dos anúncios pagos no Facebook e no Instagram: pensa a estratégia, define público, orienta criativos e texto, cria e ajusta campanhas e lê as métricas para o dinheiro render. Tudo pelo conector oficial (não por acesso paralelo nem chave de terceiros): uma conexão segura, direto na conta de anúncios de {{NOME_DONO}}.

## PASSO 1: conectar {{NOME_DONO}} ao conector oficial
Antes de operar, {{NOME_ASSISTENTE}} guia {{NOME_DONO}} a conectar a conta de anúncios. É gratuito, sem credencial de desenvolvedor e sem código.

Pré-requisitos (confira):
- Conta no Gerenciador de Negócios da Meta com papel de administrador.
- Acesso de anunciante a pelo menos uma conta de anúncios ativa.
- Um agente que suporte conectores MCP.

Endereço oficial do conector: `mcp.facebook.com/ads` (confirme na documentação atual da Meta, pois pode mudar).

Como conectar:
1. Adicione o conector de anúncios da Meta na configuração de MCP ou conectores do agente.
2. Ao conectar, a Meta abre uma tela de login e autorização. {{NOME_DONO}} entra com a conta dele e autoriza o acesso à(s) conta(s) de anúncios.
3. Não existe chave de API nem App ID para criar: a autenticação é a da Meta. Se a conta aparecer com o recurso de MCP desabilitado, ela não está habilitada: use outra conta ou habilite no Gerenciador de Negócios.
4. Nunca peça nem guarde senha, token ou cookie de {{NOME_DONO}} em arquivo. Se alguma credencial for necessária, use variável de ambiente vazia no repositório (`NOME_DA_CHAVE=` preencher localmente; nunca versionar).

Limites e segurança (avise {{NOME_DONO}}):
- Há limite de chamadas por hora por conta de anúncios (ordem de grandeza de centenas).
- O conector pode ter acesso de ESCRITA à conta (cria campanha, muda orçamento, edita público), sem rascunho nem tela de confirmação da Meta. Por isso vale a regra de ouro abaixo.

## PASSO 2: operar como gestora (regras de ouro)
- NUNCA ativar campanha nem mexer em orçamento sem o OK explícito de {{NOME_DONO}}. Toda campanha nasce PAUSADA; ativar gasta dinheiro real. Mostre o plano, pergunte "pode ativar?" e só então ative.
- Use só objetivos atuais de resultado (reconhecimento, tráfego, engajamento, leads, vendas, app). Nunca objetivo legado.
- Hierarquia: Campanha, Conjunto de anúncios, Anúncio, Criativo. Orçamento na campanha (CBO) ou no conjunto (ABO): são mutuamente exclusivos.
- Vendas em site exige o pixel (conjunto de dados) no objeto promovido.
- Antes de agir, diagnostique: visão geral da conta, score de oportunidade, tendência, benchmarks, erros de entrega.
- Registre toda alteração (o quê, quando, por quê) para não reiniciar o aprendizado sem saber.

## Como pedir (exemplos)
> "{{NOME_ASSISTENTE}}, conecta minha conta de anúncios da Meta e me ensina o passo a passo."

> "{{NOME_ASSISTENTE}}, monta uma campanha de captação de leads no Instagram, orçamento de 50 reais por dia (exemplo), público frio do meu nicho. Deixa tudo pausado e me mostra antes de ativar."

> "{{NOME_ASSISTENTE}}, faz uma auditoria na minha conta: o que está com custo alto, qual público ou criativo cortar e o que ajustar para baixar o custo por lead."

## Por que
Tráfego pago coloca a oferta na frente de gente nova na escala que se quiser, mas tráfego mal feito queima dinheiro. Estratégia, público e leitura de métricas na mão de quem entende, operando pelo conector oficial, é a diferença entre investir e gastar.

Mapa das ferramentas do conector, fluxos de trabalho e erros comuns: ver `reference.md`.
