# pozy

Consulta em 2026-12-07. Produto comercial, sem repositório público. Método: um agente de leitura de páginas (`web-fetch`) leu as páginas oficiais de `pozy.ai`; eu não reabri as páginas, então os fatos abaixo são do relato dele, com a URL de cada um. Nenhuma conta criada, nenhum token gerado, nada instalado.

## Resumo

Serviço hospedado ("the marketing brain & connector for your AI agent") que liga o Claude ou o ChatGPT às redes sociais por MCP: publicar, agendar, responder comentários e mensagens, ler métricas e gerir anúncios. Endpoint MCP citado no Reel: `https://mcp.pozy.ai/mcp`.

## Status

[CONFIRMADO] que o produto existe e o domínio oficial é `pozy.ai` (2026-12-07). O endpoint `mcp.pozy.ai` respondia 401 na varredura de 2026-12-02, o esperado para um MCP com login. **Viés comercial confirmado:** a página https://pozy.ai/about nomeia **Borja Obeso** como cofundador e linka o Instagram `@borja.obeso`, o mesmo autor do Reel sobre as 9 skills de marketing. O Reel é, também, propaganda do produto dele.

## Licença e termos

- Operado pela **Mind Ahead LLC**, "trading as Pozy", com sede nos EUA (https://pozy.ai/legal/terms e /legal/privacy). Cofundadores: Borja Obeso e Florian Darroman. Nasceu como ferramenta da Distribb, outra empresa deles (https://pozy.ai/about).
- Conteúdo: "You keep all rights to the content and data you send through Pozy." (https://pozy.ai/legal/terms). Serviço "as is". Responsabilidade limitada às taxas dos 12 meses anteriores. Lei da Flórida, foro em Miami-Dade.
- Reembolso: "Fees already paid or incurred are not refunded unless the law requires it." Cancelamento pelo painel de cobrança, sem contrato nos planos self-serve (https://pozy.ai/pricing).
- Você responde pelo que os agentes que autorizar fizerem. Cada rede social pode limitar ou encerrar o acesso e o Pozy "can't overrule them" (https://pozy.ai/).
- Não li: subprocessadores (https://pozy.ai/legal/subprocessors), DPA (https://pozy.ai/legal/dpa) e o programa de afiliados (https://pozy.ai/affiliates).

## Estrelas e data

Não se aplica (sem repositório).

## Última atividade e release

Não verificado (não li changelog nem página de status).

## Preço

Fonte: https://pozy.ai/pricing, em dólar, sem impostos, consulta de 2026-12-07.

| Plano | Preço | Canais | Pessoas |
|-------|-------|--------|---------|
| Standard | US$ 29/mês | 5 | 1 |
| Team | US$ 39/mês | 10 | ilimitadas |
| Pro | US$ 49/mês | 30 | ilimitadas |
| Ultimate | US$ 99/mês | 100 | ilimitadas |

Posts ilimitados em todos, anual com 20% de desconto, Enterprise acima de 100 canais. **Não há plano grátis**: teste de 7 dias com cartão obrigatório, uma vez por pessoa. Há cobranças extras por uso (por exemplo X API a US$ 0,015 por post, mensagens acima de 10.000 por mês, anúncios ativos acima de 500).

## Instalação

Não há código a instalar: é um conector remoto. A conexão é por OAuth no cliente MCP, **sem chave para colar** (https://pozy.ai/docs/mcp/oauth). Pela sintaxe oficial do Claude Code seria `claude mcp add --transport http <nome> https://mcp.pozy.ai/mcp`; esse comando exato **não foi testado nem confirmado na doc do Pozy**. Instalação testada: **não**.

## O que lê, escreve, rede e permissões

- Autenticação: OAuth 2.1 com PKCE S256 e registro dinâmico. Escopos `read`, `write` e `offline_access`; um grant só de `read` dá leitura apenas. Token de acesso dura 1 hora e o de renovação 30 dias. Revogação em Configurações, Connected apps (https://pozy.ai/docs/mcp/oauth).
- Redes: Instagram (publicar, métricas, DMs, comentários), TikTok (idem), YouTube e LinkedIn (sem DMs), além de Facebook, X, Threads, Pinterest, Bluesky, Google Business e outras (https://pozy.ai/docs).
- Ferramentas (30 no total, https://pozy.ai/docs/mcp/tools): `create_post`, `schedule_post`, `delete_post`, `reply_to_comment`, `send_message` (DM), `reply_to_review`, `get_analytics`, pausar e retomar campanhas. Ou seja, **escrita em contas públicas e em anúncios com gasto**.
- As redes pedem consentimento na própria tela de cada plataforma, e o Pozy diz não pedir senha (https://pozy.ai/security). Os escopos por rede estão em https://pozy.ai/docs/connect/scopes, que **não foram lidos**.

## Riscos

- Escrita pública (publicar, apagar, responder, mandar DM) disparada por um agente: um erro vira post errado ou resposta errada na sua marca.
- Controle de anúncios com gasto real.
- Dados e tokens das suas redes ficam em terceiro. Tokens "armazenados cifrados pelo subprocessador de conectividade". Retenção de logs 90 dias, faturas 7 anos. **Uso para treinar modelos: não encontrei na página de privacidade, e não confirmo que não treina.** Apagar a conta: só por e-mail para support@pozy.ai, prazo de resposta de um mês.
- Dependência de um fornecedor pequeno, preço e termos podem mudar com aviso por e-mail.
- Conflito de interesse do Reel: quem recomenda é o dono.

## Faz o que o Reel promete?

Sim quanto ao que a página descreve: conectar Instagram, TikTok, YouTube e LinkedIn para agendar, responder e ler números. A qualidade e a confiabilidade não foram testadas. A frase do Reel de que a skill sozinha "não posta nada" é verdadeira em essência: para agir é preciso um conector.

## Veredito

**instalar isolado**, se você decidir testar: conta secundária de teste, escopo `read` primeiro, nada de `write` nem de anúncios até testar, aprovação humana por ação de escrita, e só depois do teste de 7 dias com cartão, que você avalia se aceita. Registro, não criação de conta, é o que esta consulta fez. Decisão do usuário.

## Alternativas

A página de comparação do próprio Pozy (https://pozy.ai/compare, fonte interessada) cita agendadores como Buffer, Publer, Metricool, Postiz e Blotato, e APIs como Ayrshare. Nenhuma foi verificada por mim. Uma opção sem conector de agente é um agendador comum operado por humano, com o agente só gerando o texto.

## Fontes

- https://pozy.ai/ , /pricing , /about , /docs , /docs/mcp/tools , /docs/mcp/oauth , /security , /legal/terms , /legal/privacy , /compare (lidas em 2026-12-07 pelo agente `web-fetch`).
- `knowledge/repos/_metadados-2026-12-02.md` (varredura do 401).
