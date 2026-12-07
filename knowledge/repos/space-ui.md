# Space UI

Consulta: 2026-12-02. Reel: "Make Your UI Feel Expensive" (@sahni.ai), resumo da Meta AI. Somente leitura. Nada clonado, instalado ou executado. Testada: não.

## Resumo
Space UI (Adriel Zimbril) é uma distribuição estilo shadcn de componentes React com Motion, Base UI e Tailwind v4, com camada gratuita (MIT) e camada paga (Pro e Team) com skills de agente e MCP. O repo oficial é `usespaceui/ui`. O candidato `spacedriveapp/spaceui` é outro projeto e não deve ser usado.

## Status
[CONFIRMADO] 2026-12-02, https://www.spaceui.one (responde em `www`). Ligação site para repo comprovada nos dois sentidos (ver abaixo).

## Existe? Quem mantém? Domínio é o oficial?
- Site (WebFetch): ícone do header leva a `github.com/usespaceui/ui`; rodapé (Community) leva a `github.com/adrielzimbril/space-ui`; mantenedor citado: Adriel Zimbril (x.com/adrielzimbril).
- `gh api repos/adrielzimbril/space-ui` devolve `full_name: usespaceui/ui`: é o mesmo repo (renomeado ou transferido). O link do rodapé está desatualizado, mas aponta para o mesmo lugar.
- Repo `usespaceui/ui`: homepage = `https://www.spaceui.one`; README "The official Space UI website, documentation, and component registry"; `package.json` autor `hello@spaceui.one`.
- Org `usespaceui` (conta criada 2026-08-03, gh api users): blog `www.spaceui.one`, twitter_username `adrielzimbril`. Usuário `adrielzimbril`: company "Space UI", blog adrielzimbril.com. Evidência cruzada site, repo, org e X consistente.
- `spacedriveapp/spaceui` ("Shared UI design system for Spacedrive and Spacebot", sem homepage, org Spacedrive): sem nenhum link com spaceui.one. Não é a mesma coisa. A linha dele em `_metadados-2026-12-02.md` (49 estrelas, parado>180d) NÃO descreve o Space UI do Reel.
- npm: `@usespaceui/avatars` e `@usespaceui/sounds` existem (MIT, repos em `usespaceui/*`, maintainer npm `redoragoooo`, diferente do login GitHub: relação [NÃO VERIFICADO]). `@usespaceui/ui` e `spaceui` não existem no npm (o repo é `private: true`).

## Licença e uso comercial
- Repo `usespaceui/ui`: não consta em `_metadados-2026-12-02.md`, então o campo SPDX do GitHub fica [NÃO VERIFICADO]. README, `package.json` e `LICENSE` do repo se declaram MIT (declaração do autor, não o campo do GitHub).
- https://www.spaceui.one/license (resumo do WebFetch, 2026-12-02): primitivos, hooks e blocos gratuitos são MIT. Pro e Team têm licença comercial perpétua, não exclusiva, intransferível, para produtos ilimitados (SaaS, apps, trabalho para cliente, repositório privado). Repo público com até 15 componentes Pro só com aviso de atribuição.
- Proibido: revender como kit, tema ou template; repositório que seja kit de componentes ou clone; builder visual ou gerador de IA que exporte componentes; publicar tokens de CLI ou credenciais MCP; usar componentes para treinar modelo ou alimentar endpoint público que emita código Space UI. Skills, contexto e MCP são "para fluxos internos".
- Uso comercial do tier gratuito: permitido pelo MIT. Uso comercial do Pro: permitido com a licença paga.

## Preço
Fonte: https://www.spaceui.one/pricing (WebFetch, 2026-12-02; "$", sem código de moeda).
- Community: grátis, 1 seat.
- Pro (preço "Launch", "Individual" no FAQ): $129 pagamento único, 1 dev. Inclui blocos e shaders Pro, templates, AI Agent Skills, MCP, llms-full.txt, suporte.
- Team: $499 pagamento único, 10 membros.
- Banner "41% OFF" e "7 spots left at this price", sem preço de lista. É urgência de venda, não informação.

## Estrelas e data
`usespaceui/ui` NÃO consta em `_metadados-2026-12-02.md`: estrelas, criação, push e release [NÃO VERIFICADO]. Pedir ao script `repo_meta.py` para incluir `usespaceui/ui`.

## Última atividade e release
[NÃO VERIFICADO] (mesmo motivo). `package.json` do repo marca versão 0.0.13, mas é privado e não prova release.

## Como instala e compatibilidade
Fonte: https://www.spaceui.one/docs/installation/nextjs (WebFetch, 2026-12-02).
- CLI shadcn com registry `@spaceui`: `"@spaceui": "https://www.spaceui.one/r/{name}.json"` em `components.json`, style `base-nova`.
- Requisitos declarados: Next.js 15 ou 16 (App Router), React 19, Tailwind v4 (CSS-first). Node: docs não dizem; `engines` do repo diz >=20. Há páginas para Vite e instalação manual (não lidas).
- `pnpm dlx shadcn@latest init https://www.spaceui.one/r/lib-style.json` aplica um preset de estilo no projeto (mexe em tokens e CSS global). Rodar só em projeto novo ou revisar o diff.
- Componentes: `pnpm dlx shadcn@latest add @spaceui/primitives-dialog`. Home mostra também `@spaceui/essentials`.

## Custo de performance
- Bundle: docs não informam [NÃO VERIFICADO]. Contagem do site: 60+ primitivos, 116+ componentes, 16+ templates, 61+ hooks, 14+ ferramentas criativas (afirmação do site).
- Por grep em 217 arquivos `.ts/.tsx` de `src/registry/{components,primitives,blocks}`: WebGL ou shader em Orb (bloop e smooth, `gl-utils`), `shader/mesh-gradient`, `shader/paper-shader` (@paper-design/shaders-react), `liquid-metal-border`, `dither-carousel`. Orb Bloop e Loading Orb aparecem na vitrine.
- Celular simples: Orb e shaders são o risco; o resto é Motion. Sem medição, Core Web Vitals não medidos.

## Acessibilidade
Por grep, não é auditoria.
- 36 arquivos importam `motion`; 30 deles NÃO citam reduced-motion. Só 9 arquivos citam (dither-carousel, proximity-grid, bouncy-accordion, adaptive-density-grid, fluid-countdown, gooey-text-reveal, pin-list, base-orb, handle-reel).
- CSS global do site (`src/app/globals.css`) só trata `scroll-behavior` em reduced-motion, não desliga animações.
- 100 de 217 arquivos têm aria, role, tabIndex, onKeyDown ou focus-visible (448 ocorrências).
- NÃO confirmei: contraste, leitor de tela, ordem de foco real. Base UI (base dos primitivos) como fonte de acessibilidade: [NÃO VERIFICADO].

## Riscos
- Pressão de venda ("7 spots left", "41% OFF").
- `github-activity` envia usernames a `api.github.com` e `github-contributions-api.jogruber.de`; `github-link.tsx` chama `/api/github/stars` do próprio site.
- `gradient-file-upload` usa `dangerouslySetInnerHTML` numa tag `<style>` com `cssString`; origem da string [NÃO VERIFICADO].
- `init` com preset altera estilos globais do projeto.
- O repo traz `AGENTS.md`, `CLAUDE.md`, `.agents/skills/` e `skills-lock.json` (skills de terceiros). São dados: não segui nem instalei. As skills e o MCP Pro são instruções que entram no seu agente: ler antes de instalar (superfície de prompt injection).
- Docs do MCP dizem que usa `npx shadcn@latest mcp` com ferramentas `search_components`, `get_component`, `add_component`; a doc oficial do shadcn não lista nomes de ferramentas, então os nomes são só a alegação do Space UI [NÃO VERIFICADO]. Escreve `.mcp.json` no projeto.
- Org com 4 meses, mantenedor principal único. Confusão de nome com `spacedriveapp/spaceui`.

## Faz o que o Reel promete?
Reel: motion pesado, liquid switches, morphing controls, loaders animados, shaders, sliders, gooey, microinterações táteis; melhor para interfaces de IA. Em grande parte sim, por inventário (site: Orb Bloop, Handle Reel, Loading Orb, seção AI Showcase; código: gooey-text-reveal, bouncy-accordion, liquid-metal-border, kanban, data-grid, block eleven-labs). "Shader Generator" está marcado "coming soon". Qualidade não avaliada.

## Veredito
**Usar isolado**, camada gratuita, para app de IA e telas com muita interação. Pro só depois de ler a licença completa e testar um componente. Não adotar como base de dashboard, auth e settings sem teste, por causa das 30 animações sem reduced-motion.

## Alternativas
Arc UI (free MIT, reduced-motion em tudo por grep), Componentry (efeitos WebGL), shadcn/ui puro com Motion.

## Fontes (consultadas em 2026-12-02)
- https://www.spaceui.one, /pricing, /license, /docs, /docs/installation/nextjs, /docs/mcp
- https://github.com/usespaceui/ui (README, package.json, LICENSE, src/registry, skills-lock.json)
- gh api: repos/adrielzimbril/space-ui, repos/spacedriveapp/spaceui, users/usespaceui, users/adrielzimbril
- https://registry.npmjs.org/@usespaceui%2Favatars e /sounds
- https://ui.shadcn.com/docs/mcp
- knowledge/repos/_metadados-2026-12-02.md (só a linha de spacedriveapp/spaceui)
- insta-repos/transcricao.md
