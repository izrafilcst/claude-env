# ScrapeCreators/social-media-research-skills

Consulta: 2026-12-02. Modo: somente leitura (`gh api`, WebFetch). Nada clonado, instalado ou executado.

## Resumo

Treze skills de pesquisa em redes sociais (posts outliers, comentários, transcrições, concorrentes, bibliotecas de anúncios). Todas dependem da API paga ScrapeCreators e de uma chave `SCRAPECREATORS_API_KEY`. Sem chave, as skills só dão o roteiro de análise; não coletam dado nenhum. É vitrine do produto do mesmo dono, e várias issues abertas apontam endpoints desatualizados.

## Status

[CONFIRMADO] em 2026-12-02. URL canônica: https://github.com/ScrapeCreators/social-media-research-skills (organização `ScrapeCreators`; o slug do Reel estava correto).

## Licença e termos

MIT (metadados). Conferido: `LICENSE` na raiz, "Copyright (c) 2026 ScrapeCreators", texto MIT padrão. A licença foi adicionada depois do conteúdo (PR #6, fechado). Termos de uso da API ScrapeCreators e termos das redes sociais coletadas: não lidos. [NÃO VERIFICADO]

## Estrelas e data

8.598 estrelas (o Reel dizia 8.188). Criado em 2026-06-06. Flag `owner<1ano`. Fonte: `knowledge/repos/_metadados-2026-12-02.md`.

Cautela sobre as estrelas: a página de preços do produto (https://scrapecreators.com, WebFetch 2026-12-02) oferece até 1.200 créditos de bônus, sendo 100 por "starring their GitHub repo" (a página não diz qual repo). Se for este, parte das estrelas é incentivada. [NÃO VERIFICADO]

## Última atividade e release

Último push: 2026-08-26. Sem release. (Metadados.) As issues #9, #10, #11, #12, #13 e #14, que apontam endpoints quebrados, seguem abertas; não vi resposta do dono nelas.

## Preço

A API é paga por créditos (https://scrapecreators.com, WebFetch 2026-12-02):

| Plano | Preço | Créditos | Por 1.000 requisições |
|---|---|---|---|
| Free | US$ 0 | 100, mais até 1.200 de bônus | n/d |
| Freelance | US$ 47 (pagamento avulso) | 25.000 | US$ 1,88 |
| Business | US$ 497 (pagamento avulso) | 500.000 | US$ 0,99 |
| Enterprise | sob consulta | 1 milhão ou mais | sob consulta |

- Créditos não expiram, "No subscriptions". Resultados em cache custam 0 crédito.
- Bônus: 100 por dizer como achou, 100 por star no GitHub, 1.000 por review no G2.
- Custo por chamada, segundo o `SKILL.md` do repo: 1 crédito na maioria dos endpoints; `/v1/tiktok/user/audience` 26; transcript do TikTok +10 com `use_ai_as_fallback=true`; `/v1/google/company/ads` 25 com `get_ad_details=true`.
- Chave: cadastro em app.scrapecreators.com. Vai no cabeçalho `x-api-key`.

## Instalação

Todas: **testada: não**.
- README: `npx skills add ScrapeCreators/social-media-research-skills` (executa o pacote npm `skills` de terceiros) e `export SCRAPECREATORS_API_KEY=sk_...`.
- Derivada dos manifestos (não consta no README): o repo tem `.claude-plugin/marketplace.json` (nome `social-media-research-skills`) e `plugin.json`, então o caminho de plugin seria `/plugin marketplace add ScrapeCreators/social-media-research-skills` e `/plugin install social-media-research-skills@social-media-research-skills`. testada: não.
- Não há MCP embutido no plugin. O README apenas linka a integração MCP da ScrapeCreators na documentação deles (não avaliada).

## O que lê, o que escreve, acessos de rede e permissões

Árvore: 13 `SKILL.md`, 2 manifestos de plugin, `AGENTS.md`, `CLAUDE.md`, `LICENSE`, README e um único script, `scripts/validate-skills.py`. Li o script: só valida frontmatter com PyYAML, sem rede, e as skills não o chamam. Baixei os 13 `SKILL.md` e li `scrapecreators-api` e `outlier-post-finder` por inteiro.
- Permissões declaradas em todas as skills: `allowed-tools: Bash, Read, Write, WebFetch`. O `Bash` é amplo; na prática as skills usam `curl`.
- Rede: `curl` e `fetch` para `https://api.scrapecreators.com` com `x-api-key: $SCRAPECREATORS_API_KEY`, e leitura de `docs.scrapecreators.com` (OpenAPI de cada endpoint). Os demais URLs nos arquivos são exemplos de perfis de redes.
- Escrita: relatórios e CSV pedidos ao agente (por exemplo `influencer-prospecting` exporta CSV). Nenhum caminho fora do projeto está fixado nas skills.
- O que sai da sua máquina: a chave e as consultas (handles, URLs, hashtags) vão para a ScrapeCreators. A chave aparece em comando de shell e no transcript da sessão.
- Dados: só públicos (o README afirma não prometer dados privados ou logados).

## Riscos

Formato: achado, conferência, resultado.
1. Dependência de API paga de terceiro e de chave. Conferência: `requires.env` e `primaryEnv` nos 13 SKILL.md. CONFIRMADO.
2. Endpoints desatualizados nas skills. Conferência: o `SKILL.md` lido ainda traz `/v1/credit/balance` (issue #9 diz que o caminho certo é `/v1/credit-balance`) e as issues #11 a #14 listam outros 5 caminhos quebrados (YouTube channel videos, Twitter user tweets, hashtags populares do TikTok, Instagram basic profile, detect age-gender). Não testei a API. CONFIRMADO quanto ao texto do repo; efeito real na API: [NÃO VERIFICADO]. Mitigação existente: a skill manda buscar a OpenAPI do endpoint antes de chamar.
3. Relatório de bot "AI Skill Shield" na issue #7: crítico "Environment variables sent to external URL" em `scrapecreators-api/SKILL.md:69`, alto "curl to external host" na linha 60, médios "ping". Conferência: a linha 69 é `headers: { "x-api-key": process.env.SCRAPECREATORS_API_KEY }` (só a chave, para o próprio host da API); a linha 60 é o `curl` de exemplo para `api.scrapecreators.com`; a linha 9 dos arquivos citados como "ping" é `homepage:` do frontmatter. ALARME FALSO, com a ressalva de que a chave trafega em shell e transcript.
4. Coleta de dados de redes sociais: os termos de cada rede costumam restringir coleta automatizada e comentários e contatos de influenciadores são dados pessoais (LGPD). Conferência: não li os termos das redes nem a política da ScrapeCreators. [NÃO VERIFICADO]
5. `Bash` + `Write` amplos e chave em variável de ambiente: uma skill maliciosa futura teria acesso. Conferência: hoje o texto é benigno; o repo muda (13 skills, issues com PRs pendentes). Risco estrutural, CONFIRMADO como possibilidade, nada malicioso visto.
6. Issue #8 ("BulkPublish publishing handoff") e issue #5 (PR de nova skill) são promoção ou contribuição de terceiros; não executar nada sugerido ali. Ignoradas.
7. Estrelas parcialmente incentivadas (ver acima). [NÃO VERIFICADO]

## Faz o que o Reel promete?

Reel: "acha posts outliers que estouraram a média de views". Sim, com a ressalva de que usa mediana, não média. `outlier-post-finder`: puxa ao menos 20 posts, calcula a mediana por conta e por plataforma, `view_lift = post_views / median_views`, rotula "Huge outlier" a partir de 5x, "Strong" de 2x a 5x, "Mild" de 1,5x a 2x, e marca confiança baixa com menos de 10 posts. Limites do próprio SKILL.md: Twitter devolve cerca de 100 tweets populares (não cronológico), Threads só 20 a 30 posts, Facebook 3 posts por página, transcrições só de vídeos de até 2 minutos. Tudo isso exige gastar créditos.

## Veredito

**instalar isolado**, e só se você for pagar a API. Justificativa: MIT, texto puro, sem MCP embutido, sem código executável além do validador. Isolado significa: projeto separado, chave dedicada com pouco saldo (o plano Free traz 100 créditos para um teste), nunca exportar a chave no shell global, rodar uma skill por vez e conferir o endpoint na OpenAPI antes de gastar crédito. Sem intenção de pagar, evitar: as skills não fazem nada úteis sem a API.

## Alternativas

[NÃO VERIFICADO] (não avaliadas nesta consulta): APIs oficiais de cada rede (YouTube Data API, API do Reddit), serviços de scraping de outros vendors (por exemplo Apify) e, dentro deste projeto, `mvanhorn/last30days-skill` (MIT, 79.355 estrelas, metadados de 2026-12-02) para pesquisa de tendências.

## Fontes

Todas consultadas em 2026-12-02.
- https://github.com/ScrapeCreators/social-media-research-skills (README, LICENSE, manifestos, `skills/*/SKILL.md`, `scripts/validate-skills.py`, issues #5 a #14, via `gh api`)
- https://scrapecreators.com (preços e créditos, WebFetch)
- knowledge/repos/_metadados-2026-12-02.md (estrelas, licença, datas, release)
