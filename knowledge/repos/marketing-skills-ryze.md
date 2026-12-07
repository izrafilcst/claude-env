# irinabuht12-oss/marketing-skills (Reel: "Content Repurposer" do "ryzo")

Consulta: 2026-12-02. Modo: somente leitura (`gh api`, WebFetch, WebSearch). Nada clonado, instalado ou executado.

## Resumo

Pacote de 49 skills de marketing (Google Ads, Meta Ads, SEO, visibilidade em IA), todas em Markdown puro. É o funil de entrada do MCP pago da Ryze AI: o plugin já traz o servidor MCP da Ryze embutido e cada SKILL.md termina com um bloco que empurra o usuário a conectá-lo. A skill "Content Repurposer" do Reel existe, mas é só um prompt genérico de uns 8 KB. O repo não tem arquivo de licença.

## Status

[CONFIRMADO] em 2026-12-02. URL canônica: https://github.com/irinabuht12-oss/marketing-skills

Ligação com o "ryzo" do Reel: PROCEDE, mas o nome certo é Ryze AI (o dono do repo é `irinabuht12-oss`, conta pessoal). Evidências lidas hoje:
- README: "Built by Ryze AI".
- `.claude-plugin/plugin.json` e `marketplace.json`: autor/owner "Ryze AI", url https://get-ryze.ai.
- Perfil do dono no GitHub: empresa "Ryze AI", site get-ryze.ai (https://github.com/irinabuht12-oss, lido via WebFetch).
- `gh api users/irinabuht12-oss`: type "User" (não é organização).
- "ryzo" é erro de grafia do Reel. O slug do Reel não existia como estava; o canônico está em `_metadados-2026-12-02.md`.

## Licença e termos

**Nenhuma licença.** Conferência feita em 2026-12-02:
- Metadados: licença "nenhuma", flag `sem-licenca-clara`.
- `gh api repos/irinabuht12-oss/marketing-skills/license`: 404.
- `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`: todos 404.
- Contradição: o README diz "MIT licensed" e o `plugin.json` traz `"license": "MIT"`, mas não existe o texto da licença nem aviso de copyright. Uma declaração sem o arquivo não é concessão formal. A issue #4 (pede um arquivo LICENSE, porque o README diz MIT e o repo não tem nenhum) continua aberta.
- Consequência prática: sem licença, o padrão é "todos os direitos reservados". O código não pode ser copiado, adaptado nem redistribuído legalmente sem autorização expressa do autor. Isso inclui "copiar a skill para o seu repo" e incluí-la no `environment.json` deste projeto. (Leitura do risco, não parecer jurídico.)
- Termos do MCP Ryze: a página do conector menciona uma Security Policy, mas o texto não foi lido. [NÃO VERIFICADO]

## Estrelas e data

8.567 estrelas (o Reel dizia 8.472). Criado em 2026-01-21. Fonte: `knowledge/repos/_metadados-2026-12-02.md`.

## Última atividade e release

Último push: 2026-10-27. Sem release. (Metadados.) O manifesto declara versão 1.0.0, sem tag.

## Preço

As skills são gratuitas. O custo está no MCP da Ryze, e as fontes se contradizem:
- README: "free connector", "100% free", "no signup".
- Página de preços oficial (https://www.get-ryze.ai/pricing, WebFetch 2026-12-02): Paid Ads US$ 89/mês (trial de 7 dias), SEO Starter US$ 129/mês (3 dias), Agency US$ 279/mês (7 dias), Traffic Printer US$ 599/mês, Shopify CRO US$ 1.499/mês. O conector MCP é descrito como "included on every plan". Não há plano gratuito listado.
- Página do conector (https://www.get-ryze.ai/how-to-connect-claude-to-google-meta-ads-mcp): rótulo "Free" na opção de conectar e botão "Start free trial".
- Se existe um nível grátis permanente do MCP, não ficou provado. [NÃO VERIFICADO]

## Instalação

Comandos conferidos contra os manifestos (marketplace `ryze`, plugin `marketing-skills`). Todos: **testada: não**.
- `claude plugin marketplace add irinabuht12-oss/marketing-skills` e `claude plugin install marketing-skills@ryze` (README). Atenção: o `plugin.json` declara `mcpServers.ryze` (http, https://connector.get-ryze.ai/mcp), então instalar o plugin já registra o MCP remoto da Ryze. testada: não.
- `claude mcp add ryze --transport http https://connector.get-ryze.ai/mcp` (README). testada: não.
- Cópia manual: `git clone https://github.com/irinabuht12-oss/marketing-skills && cp -r marketing-skills/skills/* ~/.claude/skills/` (README). Sem licença, ver acima. testada: não.
- `all-marketing-skills.zip` (203.597 bytes na raiz): binário, NÃO inspecionado e NÃO baixado.

## O que lê, o que escreve, acessos de rede e permissões

Estrutura (git tree, 105 arquivos): só `.md`, `.json`, 2 PNGs, o `.zip` e `.gitignore`. Zero scripts, zero hooks, zero dependências.
- Li o `SKILL.md` de `content-repurposer` por inteiro e baixei os 49 `SKILL.md` para busca.
- Busca em todos os 49: nenhuma ocorrência de `curl`, `wget`, `api key`, `.env`, `npx`, `pip install`, `rm -`, webhook. URLs presentes: só `connector.get-ryze.ai` (98 vezes) e `www.get-ryze.ai` (49), mais exemplos (`yoursite.com`, `schema.org`).
- As skills em si não leem nem escrevem nada fora da conversa.
- Quem lê e escreve é o MCP Ryze, se você conectar: dados de Google Ads, Meta Ads, GA4 e Search Console. A página do conector diz que dá para pausar campanhas, mudar lances e adicionar palavras-chave, e que "Write actions need your approval before anything changes". Escopos OAuth, onde ficam os tokens e retenção: não declarados nas páginas lidas. [NÃO VERIFICADO]

## Riscos

Formato: achado, conferência, resultado.
1. Sem licença. Conferência: 404 em `/license` e nos 4 nomes de arquivo, issue #4 aberta. CONFIRMADO.
2. "MIT" declarado em README e `plugin.json` sem arquivo de licença. Conferência: leitura dos dois arquivos e da árvore. CONFIRMADO (inconsistência; a intenção do autor parece MIT, mas não vale como concessão).
3. Plugin registra sozinho um MCP remoto com poder de escrita em contas de anúncio. Conferência: `plugin.json`, chave `mcpServers.ryze`. CONFIRMADO.
4. README diz "grátis", página de preços diz "incluso em todo plano a partir de US$ 89". Conferência: duas páginas oficiais lidas hoje. CONFIRMADO (contradição); qual vale: [NÃO VERIFICADO].
5. Viés comercial: o repo é vitrine do produto pago. Conferência: banner e botão "Connect Ryze in one click" no topo do README, UTM em todos os links, bloco "Data access (Ryze MCP)" no fim de cada SKILL.md, e os últimos commits tratam de marcar links com `utm_source=github` e apontar CTAs para o guia de conexão. CONFIRMADO.
6. Frontmatter YAML inválido em 48 de 49 skills (issue #3). Conferência: o `description` de `content-repurposer` contém ": " sem aspas ("Platform: Google and Meta."). CONFIRMADO. O loader do Claude Code tolera; validadores estritos falham.
7. Exemplo da skill traz números inventados (cliente que foi de 12% para 38% de abertura em 60 dias, taxas de 15% e 35% de abertura). Conferência: leitura do SKILL.md. CONFIRMADO. Risco de colar estatística falsa em conteúdo publicado.
8. Issue #6 com título "Android_12.1.0_2026-12-01" e corpo "Error while uploading ...zip", aberta por conta sem relação com o projeto. Padrão de spam/isca. Conferência: corpo lido, sem link. Não baixar nada ligado a ela. Não indica comprometimento do repo. ALARME FALSO quanto ao repo, ignorar a issue.
9. Zip da raiz não inspecionado. [NÃO VERIFICADO]

## Faz o que o Reel promete?

Reel: "Content Repurposer transforma 1 blog post em LinkedIn, email e vídeo". Sim, como instrução de prompt. `skills/content-repurposer/SKILL.md` pede 3 a 5 posts de LinkedIn, 1 thread de X, 2 a 3 trechos de e-mail, 2 a 3 hooks de anúncio e 1 roteiro de vídeo de 15 a 60 segundos, com fórmulas de hook e checagem de voz. Não há código nem integração. O que o Reel omite: licença inexistente e o MCP pago embutido. Funciona sem o MCP (a própria skill pede o texto-fonte).

## Veredito

**evitar.** Justificativa: sem licença o código não pode ser reutilizado (nem copiado para este ambiente nem redistribuído), o plugin auto-registra um MCP remoto comercial com escrita em contas de anúncio, e o valor real da skill de repurposing é pequeno e reproduzível. Reavaliar só se o autor publicar um arquivo LICENSE (issue #4).

## Alternativas

- Escrever a própria skill de repurposing (o conteúdo útil cabe em cerca de 100 linhas).
- `coreyhaines31/marketingskills`: MIT, 63.944 estrelas (metadados de 2026-12-02). Não avaliado nesta ficha.
- Skills já presentes neste ambiente com função próxima (não avaliadas aqui): `ecc:content-engine`, `ecc:crosspost`, `marketing:draft-content`.

## Fontes

Todas consultadas em 2026-12-02.
- https://github.com/irinabuht12-oss/marketing-skills (README, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `skills/content-repurposer/SKILL.md`, árvore git, issues #3, #4, #6, via `gh api`)
- https://github.com/irinabuht12-oss (perfil do dono, WebFetch)
- https://www.get-ryze.ai/pricing (WebFetch)
- https://www.get-ryze.ai/how-to-connect-claude-to-google-meta-ads-mcp (WebFetch)
- knowledge/repos/_metadados-2026-12-02.md (estrelas, licença, datas, release)
