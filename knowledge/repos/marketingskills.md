# coreyhaines31/marketingskills

Ficha de verificação, consulta em 2026-12-02. Somente leitura: nada clonado, instalado ou executado. Leitura por `gh api repos/.../contents` (ver Fontes).

## Resumo

Coleção de 53 skills de marketing em Markdown (CRO, copywriting, SEO, cold email, preços, lançamento, analytics, anúncios e outras) mais uma pasta `tools/` com CLIs Node e guias de integração. O Reel citou `marketing-skills`, que não existe como repo; esse é o nome do plugin dentro do repo `marketingskills` (sem hífen). Parte do financiamento vem de parceiros pagos, com divulgação.

## Status

[CONFIRMADO] em 2026-12-02: https://github.com/coreyhaines31/marketingskills (slug `coreyhaines31/marketing-skills` não existe, conforme `_metadados-2026-12-02.md`; `marketing-skills` é o `name` do plugin em `.claude-plugin/plugin.json`).
Owner: conta `coreyhaines31` criada em 2017-12-24, nome "Corey Haines" (https://api.github.com/users/coreyhaines31, 2026-12-02). Site do projeto declarado: marketing-skills.com (campo homepage do repo; não consultei o domínio).

## Licença

MIT (`_metadados-2026-12-02.md`).

## Estrelas e data

63.944 estrelas em 2026-12-02 (`_metadados-2026-12-02.md`). Flag da triagem: `novo+muitas-estrelas` (criado em 2026-01-15), sinal fraco isolado conforme a nota de calibração do arquivo de metadados.

## Última atividade e release

Último push 2026-12-01. Release v2.14.30 (2026-12-01). Fonte: `_metadados-2026-12-02.md`.

## Instalação

Comandos do README (https://github.com/coreyhaines31/marketingskills/blob/main/README.md, lido em 2026-12-02). Testada: não.

Plugin do Claude Code (nome do marketplace `marketingskills`, plugin `marketing-skills`, conferido em `.claude-plugin/marketplace.json`):
```
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills
```
Instalação seletiva via `npx skills add` (pacote npm de terceiros, `vercel-labs/skills`), que o README documenta assim, e com a dica `-a claude-code` quando rodado de dentro de uma sessão:
```
npx skills add coreyhaines31/marketingskills --skill cro copywriting
npx skills add coreyhaines31/marketingskills -a claude-code
```
Há ainda clonar e copiar `skills/*`, submódulo git, ZIPs por skill nos Releases e SkillKit. Para este ambiente, a cópia manual de poucas skills evita carregar 53 descrições no contexto.

## O que lê, o que escreve, acessos de rede e permissões

Plugin: `.claude-plugin/plugin.json` declara apenas `"skills": "./skills"`. Sem hooks, sem servidor MCP, sem `allowed-tools` nos `SKILL.md` que amostrei (53 arquivos baixados; `grep` por `allowed-tools` retornou zero). Contagem de 53 `SKILL.md` feita na árvore do repo (https://api.github.com/repos/coreyhaines31/marketingskills/git/trees/main?recursive=1, 2026-12-02).

Lê e escreve:
- Lê `.agents/product-marketing.md` do projeto (ou `.claude/product-marketing.md`) antes de qualquer skill. A skill `product-marketing` cria e atualiza esse arquivo.
- Skills como `aso` e `competitor-profiling` pedem WebFetch ou Firecrawl para páginas públicas.
- `skills/conversion-tracking/scripts/*.py`: dois utilitários locais (`build_recipe.py`, `check_recipes.py`), só `argparse`, `json`, `re`, `pathlib`; sem rede.
- `skills/reverse-engineer-marketing/scripts/teardown.mjs` (101 KB, Node 18+): faz `fetch` com `redirect: 'follow'` (linhas 523 e 925) para sites analisados, `crt.sh`, Wayback e a API do SEC. Lê `SCRAPECREATORS_API_KEY`, `GITHUB_TOKEN` ou `GH_TOKEN` e `SEC_USER_AGENT` do ambiente. Escreve CSV em `--out`. Só roda se a skill mandar e você aprovar o Bash.
- `tools/clis/*.js` (69 arquivos): CLIs de um arquivo só, sem dependências, que leem chaves de variáveis de ambiente e chamam a API do fornecedor. Conferi todos os hosts nos arquivos: são domínios dos próprios fornecedores (Ahrefs, Semrush, Google, Meta, LinkedIn, Resend, Klaviyo e outros); nenhuma chamada a `child_process` nem escrita em disco; três CLIs apenas leem um arquivo de entrada. O plugin não os carrega: só rodam se você os chamar e fornecer chaves.
- `tools/SETUP.md` orienta criar `.env.marketing` no projeto com `umask 077` e preencher segredos num editor local.

Rede: nenhuma no plugin em si. Rede só via WebFetch das skills, `teardown.mjs` e CLIs opcionais.

## Riscos

1. `teardown.mjs` busca URLs controladas pelo site analisado, sem validação de host, com `redirect: 'follow'` e sem teto para sitemap `.gz` descompactado. Issue aberta #1094 (2026-12-01, https://github.com/coreyhaines31/marketingskills/issues/1094) descreve SSRF e bomba de gzip; o autor da issue declara que o achado veio de revisão assistida por Claude Code e que ele o conferiu no código. Conferência minha: o `redirect: 'follow'` aparece de fato nas linhas 523 e 925; não reproduzi o ataque. Resultado: CONFIRMADO, sem correção na data. Mitigação: só rodar contra o domínio pretendido, num contêiner, ou não rodar.
2. CLIs em `tools/clis` podem agir de verdade se você fornecer chaves: o README mostra `resend send ...` (e-mail real), há CLIs de outbound (`instantly`, `lemlist`) e de anúncios (`google-ads`, `meta-ads`). Resultado: risco só existe se você configurar chaves; manter fora deste ambiente.
3. Conflito de interesse divulgado: programa de parceiros pagos (README e `tools/PARTNERS.md`: Converly, Ploy, AISA, Omnia, Livestorm na data) e ferramentas da própria casa do autor (Truelist, Magister). O documento afirma que patrocínio não altera as recomendações das skills e há um eval de consciência de ferramentas (`evals/tool-awareness`); não validei o efeito. Resultado: tratar menções a ferramentas como sugestão comercial possível.
4. Injeção indireta: skills que fazem WebFetch leem conteúdo de terceiros. O repo tem um workflow `check-hidden-content.yml` para barrar texto oculto nas skills em PRs (arquivo lido; efetividade não testada).
5. Cobertura da leitura: li o manifesto, o README, `PARTNERS.md`, `SETUP.md`, os 53 `SKILL.md` (por busca de padrões, não linha a linha), os scripts Python e o início e os pontos de rede do `teardown.mjs`. Não li os 69 CLIs linha a linha, só hosts, `child_process` e escrita em disco. "Sem indício de malware ou exfiltração" vale só para a amostra lida.
6. Nome: quem instalar por `marketing-skills` como slug de repo falha; o plugin é `marketing-skills@marketingskills`.

## Faz o que o Reel promete?

Sim, no que é verificável. Promessa: 50 ou mais skills numa instalação cobrindo copy, pricing, cold email, teste A/B, lançamento e analytics. Contei 53 `SKILL.md`, e `copywriting`, `pricing`, `cold-email`, `ab-testing`, `launch` e `analytics` existem. São instruções em Markdown: a qualidade do conteúdo não foi testada.

## Veredito

**instalar**, de forma seletiva.
Justificativa: superfície executável pequena e sem hooks nem MCP; licença MIT; mantenedor com conta de 2017 e processo de CI visível. O que pesa contra é redundância e custo de contexto: você já tem `marketing:*` e `ecc:*` cobrindo SEO, campanhas, e-mail e conteúdo, e 53 descrições carregadas pesam na lista de skills. Instalar só as que não se sobrepõem (por exemplo `cro`, `pricing`, `cold-email`, `ab-testing`, `launch`, `copywriting`) por `--skill` ou cópia manual. Não rodar `teardown.mjs` fora de contêiner até a issue #1094 fechar. Não configurar chaves de `tools/clis` neste ambiente.

## Alternativas

- Já instaladas: `marketing:seo-audit`, `marketing:campaign-plan`, `marketing:content-creation`, `marketing:draft-content`, `marketing:email-sequence`, `marketing:brand-review`, `marketing:competitive-brief`, `marketing:performance-report`; `ecc:seo`, `ecc:content-engine`, `ecc:market-research`, `ecc:marketing-campaign`. Cobrem SEO, plano de campanha, e-mail, conteúdo e concorrentes em termos genéricos.
- O que o marketingskills acrescenta e as suas não cobrem de forma óbvia: CRO de página e formulário, preços, cold email B2B, teste A/B, onboarding, churn, programa de indicação. Não comparei a profundidade lado a lado.
- Outro repo do mesmo lote, de outro autor: `irinabuht12-oss/marketing-skills` (8.567 estrelas, flag `sem-licenca-clara` nos metadados). Não lido aqui; sem licença clara, não instalar sem ler.

## Fontes (todas consultadas em 2026-12-02, via `gh api`)

- Metadados do lote: `knowledge/repos/_metadados-2026-12-02.md`
- https://github.com/coreyhaines31/marketingskills
- https://github.com/coreyhaines31/marketingskills/blob/main/README.md
- https://github.com/coreyhaines31/marketingskills/blob/main/.claude-plugin/plugin.json
- https://github.com/coreyhaines31/marketingskills/blob/main/.claude-plugin/marketplace.json
- https://github.com/coreyhaines31/marketingskills/blob/main/tools/PARTNERS.md
- https://github.com/coreyhaines31/marketingskills/blob/main/tools/SETUP.md
- https://github.com/coreyhaines31/marketingskills/blob/main/tools/clis/README.md
- https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/scripts/teardown.mjs
- https://github.com/coreyhaines31/marketingskills/blob/main/skills/conversion-tracking/scripts/build_recipe.py
- https://github.com/coreyhaines31/marketingskills/blob/main/.github/workflows/check-hidden-content.yml
- Issue: https://github.com/coreyhaines31/marketingskills/issues/1094
- Owner: https://api.github.com/users/coreyhaines31
