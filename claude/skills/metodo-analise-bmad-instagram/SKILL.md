---
name: metodo-analise-bmad-instagram
description: Analisa um perfil de Instagram em quatro pilares (marca, mercado, auditoria, direcao), calcula score de autenticidade, monta escada de valor e plano de crescimento de 30 dias dia a dia. Use quando {{NOME_DONO}} pedir auditoria de perfil, plano de conteudo de 30 dias ou diagnostico de um cliente.
---

# Analise de perfil de Instagram (4 pilares) + plano de 30 dias

Resumo do metodo, em palavras proprias. {{NOME_ASSISTENTE}} executa ou delega, valida e entrega a {{NOME_DONO}}.

## Os 4 pilares (cada um recebe nota de 0 a 100; a nota total e a media)
- **Marca**: identidade, arquetipo, tom de voz, 3 pilares de comunicacao, consistencia visual, diferencial, 3 lacunas.
- **Mercado**: nicho e subnicho, tamanho, concorrencia, posicionamento (lider, seguidor, nicho), tendencias, oportunidades, referencias de frequencia e formato do nicho.
- **Auditoria**: desempenho, engajamento, autenticidade da audiencia, tipos de conteudo, 3 gargalos, 3 pontos fortes, 3 pontos fracos.
- **Direcao**: estrategia central, ganhos rapidos, plano de 90 dias em 3 fases, mix de formatos, ganchos, monetizacao basica.

## Pipeline (10 etapas)
1. **Coleta** do perfil publico e dos ultimos ~60 posts (seguidores, bio, link, curtidas, comentarios, formato, data, legenda). Respeitar limites da plataforma: poucos perfis por hora, um por vez; perfil privado so com acesso legitimo.
2. **Score de autenticidade (0 a 100, local, sem API)**: compara engajamento com a faixa esperada (menos de 10 mil seguidores: 4 a 8%; 10 a 100 mil: 2 a 4%; 100 mil a 1 milhao: 1 a 2%; acima: 0,5 a 1%), a relacao entre curtidas e comentarios, a regularidade do engajamento ao longo dos posts e a relacao seguidores/seguindo. Termina em veredicto textual.
3. **Analise dos 4 pilares** por modelo de linguagem, em JSON estruturado, com resumo executivo (3 a 5 frases) e conclusao com 3 movimentos urgentes.
4. **Link da bio**: abrir a pagina de destino e registrar oferta, preco e chamada.
5. **Monetizacao**: escada de valor com no minimo 4 niveis; cada produto com 2 a 3 funis (tipo, 4 etapas, conversao, custo de aquisicao, investimento); recorrencia; projecao de faturamento em 3 cenarios (conservador, moderado, agressivo) com premissas.
6. **Plano de 30 dias**: estrategia geral (diagnostico, 3 alavancas, KPIs semanais) e calendario das 4 semanas; cada dia traz formato, gancho, conteudo, chamada para acao, 6+ hashtags, horario e referencia de inspiracao; cada semana traz tema, meta, 5 a 10 ideias de stories e uma acao de crescimento.
7. **Site de diagnostico** em HTML escuro responsivo com 7 a 8 abas (resumo, marca, mercado, auditoria, direcao, monetizacao, plano 90 dias, plano 30 dias).
8. **Publicacao** em um subdominio proprio do cliente, em hospedagem estatica, com HTTPS.
9. **Registro** do resultado em banco de dados para historico e busca.
10. **Arquivos locais**: guardar HTML e JSONs antes de publicar.

## Regras inviolaveis
1. Meta padrao do plano de 30 dias: +10% de seguidores. Foco em vendas so se {{NOME_DONO}} pedir.
2. Produto acima de R$ 2.000 exige atendimento automatizado de qualificacao e fechamento humano.
3. Cada produto da escada tem 2 ou 3 funis, nunca menos.
4. Nunca inventar dado: sem informacao, escrever "dados insuficientes".
5. Salvar tudo localmente antes de publicar.
6. Sem travessoes no texto gerado; portugues do Brasil com acentuacao completa.
7. Nao rodar duas analises do mesmo perfil em paralelo.

## Checklist de entrega
- [ ] Score de autenticidade com veredicto
- [ ] 4 notas + nota total, resumo executivo e conclusao
- [ ] Escada com 4+ niveis, cada produto com 2-3 funis
- [ ] Projecao em 3 cenarios com premissas
- [ ] Calendario com no minimo 28 dias completos, stories e acao de crescimento por semana
- [ ] Site responsivo, no ar com HTTPS (status 200)
- [ ] Registro salvo e arquivos locais guardados

## Credenciais
Chaves de modelo de linguagem, de hospedagem e de DNS ficam em variaveis de ambiente vazias no inicio; preencher e nunca versionar:
```
LLM_API_KEY=        # preencher; nunca commitar
HOSTING_CHAVE=      # preencher; nunca commitar
DNS_CHAVE=          # preencher; nunca commitar
```
