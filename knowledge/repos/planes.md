# Planes

Consulta: 2026-12-02. Reel: "Make Your UI Feel Expensive" (@sahni.ai), resumo da Meta AI. Somente leitura (gh api, WebFetch, WebSearch, curl só para HEAD e leitura de metadados npm). Nada clonado, instalado ou executado. Testada: não.

## Resumo
O domínio do Reel está errado. `usplanes.com` não serve nada. O produto real é **Planes em `useplanes.com`** (com "e"): registry shadcn pago e de código fechado de componentes React animados (Motion, Tailwind v4), com 5 itens gratuitos, instalação via MCP do shadcn e um "agent kit" pago. Mantenedor único: Ashish Gogula. Não é "descartado": é verificável, mas não auditável antes de comprar.

## Status
- Produto: [CONFIRMADO] 2026-12-02, https://useplanes.com.
- Que o "Planes" do Reel é este produto: [NÃO VERIFICADO] como fato, forte como inferência. O nome, "componentes com suporte a MCP" e "instala via MCP" batem. O domínio do Reel (`usplanes.com`) não bate e não foi provado que seja o mesmo dono.

## Existe? Quem mantém? Domínio é o oficial?
- Site (WebFetch): mantenedor Ashish Gogula, link x.com/ashishgogula, contato support@useplanes.com, merchant of record Polar. Sem entidade legal nem localização.
- GitHub: usuário `ashishgogula` (Design Engineer, conta de 2019, twitter_username `ashishgogula`, igual ao X do site).
- Esse mesmo usuário abriu o PR https://github.com/shadcn-ui/ui/pull/11950 ("add @useplanes registry"): namespace `@useplanes`, homepage `https://useplanes.com`, URL `https://useplanes.com/r/{name}.json`. O PR está ABERTO desde 2026-09-18, sem nenhuma revisão (último follow-up do autor em 2026-11-02). Ou seja, `@useplanes` NÃO está no diretório oficial do shadcn.
- npm: `@useplanes/cli` 0.1.1, licença UNLICENSED, homepage useplanes.com, sem campo repository, maintainer npm `agogula` (relação com `ashishgogula` [NÃO VERIFICADO]), criado 2026-06-18, modificado 2026-09-18.
- Repo público do Planes: nenhum. `gh search repos` por "useplanes" não achou; os repos públicos do autor não incluem o Planes.
- Colisões de nome sem relação: Plane (plane.so, gestão de projetos), `mcp-planes-server` (MCP para o Plane), `usplanes.com` (ver Riscos).

## Buscas feitas
1. WebSearch "Planes UI components MCP server registry shadcn Planes": só MCPs do shadcn e de terceiros.
2. WebSearch "usplanes.com": só sites de aviões (corretoras, fóruns). Nada de UI.
3. WebFetch https://usplanes.com: sem resposta em 30 s. `getent` resolve `usplanes.com` e `www` para 76.223.54.146 e 13.248.169.48; `curl -I` em http e https dá timeout. Nenhum conteúdo lido.
4. WebSearch (modo extended) "Planes React component library MCP server ... planes.dev OR planes.ui": achou useplanes.com e o PR #11950.
5. WebFetch em useplanes.com, /about, /terms, /llms.txt, /components/mcp, /components/installation, /r/registry.json, /r/cover-flow.json, /r/segmented-control.json; WebFetch do PR; npm `@useplanes/cli`; gh api users/ashishgogula; gh search repos.
6. WebFetch /docs/mcp e /mcp: 404 (a página certa é /components/mcp).

## Licença e uso comercial
Fonte: https://useplanes.com/terms (resumo do WebFetch, 2026-12-02). Licença de uso do código-fonte, não transferência de propriedade. Uso comercial permitido em seus próprios projetos e de clientes, sem atribuição, sem limite de projetos. 1 dev por licença Pro e Exclusive; Team 5 ou 10 devs. Proibido redistribuir, revender, sublicenciar ou publicar o código Pro (inclusive em repo público ou marketplace). Chave não pode ser compartilhada; pode ser revogada. O agent kit tem a mesma licença. CLI: UNLICENSED. Sem repo, o campo de licença do GitHub não se aplica.

## Preço
Fonte: https://useplanes.com/ (WebFetch, 2026-12-02), pagamento único, "$" sem código de moeda.
- Pro: $129 (regular $149), 1 dev.
- Exclusive: $169 (regular $239), inclui agent kit, pedidos de componente e suporte prioritário.
- Team: $399 para 5 seats ($80 por dev); opção de 10 seats sem preço listado.
- Upgrade Pro para Exclusive: $39.
- Reembolso: nenhum ("all sales are final", /terms).

## Estrelas e data
Não se aplica: sem repo público. Não consta em `_metadados-2026-12-02.md`.

## Última atividade e release
`@useplanes/cli` 0.1.1 (modificado 2026-09-18, npm). PR do shadcn com atividade até 2026-11-02. Página de changelog existe no site (não lida). Datas de componentes novos: [NÃO VERIFICADO].

## Como instala e compatibilidade
- Grátis, sem chave: `npx shadcn add https://useplanes.com/r/segmented-control.json` (copia o fonte para `components/ui/`).
- Pro (docs /components/installation): `npx @useplanes/cli init --key <chave>` mescla o registry `@useplanes` no `components.json` e grava a chave em `.env.local`; ou setup manual com registry `@useplanes` = `https://useplanes.com/api/registry/{name}` e header `Authorization: Bearer ${PLANES_LICENSE_KEY}`. Depois `npx shadcn add @useplanes/<slug>`.
- Requisitos: React, Tailwind v4 e `motion`; `lucide-react` em alguns. Versões exigidas: [NÃO VERIFICADO] (a doc de instalação não lista). Next.js: o site cita Next/TypeScript como stack; versão [NÃO VERIFICADO].
- Registry público `/r/registry.json`: li os primeiros 100.000 de 226.596 caracteres. Vi 118 itens, 5 gratuitos (segmented-control, number-stepper, otp-input, thinking-loader, cover-flow) e 113 Pro. O site fala em 240+; o resto da lista não foi lido. Itens Pro vêm sem campo `files` no JSON público: o código só aparece depois de comprar.

## MCP (o que expõe, como autentica, onde grava)
Fonte: https://useplanes.com/components/mcp e https://ui.shadcn.com/docs/mcp, 2026-12-02 (resumos de WebFetch).
- Servidor: NÃO é um MCP próprio. É o MCP oficial do shadcn (`npx shadcn@latest mcp`) lendo o registry `@useplanes` configurado no `components.json`.
- Ferramentas: nem a página do Planes nem a doc do shadcn listam os nomes das ferramentas. [NÃO VERIFICADO]. Capacidades descritas: navegar, buscar e instalar componentes por linguagem natural.
- Autenticação: header `Authorization: Bearer ${PLANES_LICENSE_KEY}` no registry do `components.json`; a chave fica em `.env.local` (o shadcn expande a variável na hora da requisição). Só vale para itens Pro; itens gratuitos não pedem chave.
- Arquivos que ele toca: `.mcp.json` (raiz do projeto, registra o servidor), `components.json` (entrada `@useplanes`), `.env.local` (chave), `AGENTS.md` ou `CLAUDE.md` (trecho opcional que diz ao agente que o Planes existe) e `components/ui/` (código instalado). Instalar dependências npm (motion, lucide-react, class-variance-authority) é efeito do `shadcn add`.
- Regra: código importado por MCP é código de terceiros. Antes de aceitar, leia o diff de `components/ui/` e do `package.json`, e configure o Claude Code para pedir confirmação em `add`. Não deixe o agente rodar `add` sem revisão.
- O `@useplanes/cli init` executa código fechado de terceiro (UNLICENSED, sem repo). Prefira o setup manual no `components.json`. O que o CLI faz além do descrito na doc: [NÃO VERIFICADO] (não li o pacote).
- O agent kit (5 skills, pago) são instruções para o seu agente: ler antes de instalar (superfície de prompt injection). Não li.

## Custo de performance
- Bundle: não informado [NÃO VERIFICADO].
- O PR descreve o catálogo como "AI/agent UI, carousels, controls, physics, text effects, and WebGL". Nomes no registry (ascii-webgl, fluid-field, wind-tunnel, cloud-sea) sugerem efeitos pesados nos itens Pro. Não dá para medir sem comprar.
- cover-flow (grátis) não usa WebGL: CSS 3D e filtro SVG (`feTurbulence`, `feDisplacementMap`) para o reflexo. Filtros SVG podem pesar em celular simples. Tem hook de áudio (`cover-flow-audio`), registry dependency separada que não li. Core Web Vitals não medidos.

## Acessibilidade
Só 2 dos 5 itens gratuitos lidos, por resumo de WebFetch do JSON (não é auditoria). Os 113 Pro visíveis: [NÃO VERIFICADO], código fechado.
- cover-flow: `useReducedMotion` (zera rotação e duração), teclado com setas (RTL) e Enter/Espaço, `role="region"`, `aria-roledescription="carousel"`, `aria-label`, `tabIndex 0`, `aria-hidden` nos decorativos. Ponto fraco: usa `focus:outline-none` e não apareceu `focus-visible`; foco pode ficar invisível.
- segmented-control: `useReducedMotion`, `tablist`/`tab`, `aria-selected`, roving tabindex, setas/Home/End, `focus-visible:ring-2`.
- Não confirmei contraste nem leitor de tela.

## Riscos
- Domínio do Reel é outro: `usplanes.com` resolve para IPs da AWS, não serve conteúdo e só aparece em buscas de aviação. Não visitar no navegador, não pagar, não colar chave ali. Se for typosquat, não consegui provar; trate como não confiável.
- Código Pro fechado e sem reembolso: você compra sem ver o fonte. Preço "regular vs launch" é promoção.
- Mantenedor único sem entidade legal visível; pagamento via Polar.
- Chave de licença sai em header para `useplanes.com` em todo install Pro e fica em `.env.local`. Vazar a chave = perder a licença. Confirmar que `.env.local` está no `.gitignore`.
- PR no diretório do shadcn parado sem revisão: namespace `@useplanes` não verificado pelo shadcn.
- Contagem: 118 itens lidos vs 240+ no site. A leitura foi truncada, não é divergência provada.
- Itens gratuitos importam `@/lib/utils`, que não está declarado como dependência do registry em cover-flow. Pode quebrar a instalação em projeto sem `cn`.

## Faz o que o Reel promete?
Reel: "componentes prontos pra produção com suporte a MCP, você importa e instala via MCP; melhor pra produção e dashboards". MCP: sim, confirmado (pelo MCP oficial do shadcn, não por MCP próprio). "Prontos pra produção" e "dashboards": [NÃO VERIFICADO] para o Pro; os nomes do catálogo (logo-flare, prism, wind-tunnel, cloud-sea, code-rain, ascii-webgl) apontam mais para vitrine e efeitos do que para dashboard. Os 5 itens gratuitos (segmented-control, number-stepper, otp-input, thinking-loader, cover-flow) são controles e UI de IA.

## Veredito
**Evitar** por enquanto para produção e dashboard (a promessa central do Reel, instalar via MCP sem copiar código, é a parte de maior risco). Se quiser avaliar: só os 5 itens gratuitos, por URL direta, em projeto descartável, sem `@useplanes/cli` e sem MCP. Comprar Pro só depois de ver o fonte de um item Pro (peça uma amostra ao autor) ou aceitar o risco de não ter reembolso. Tipo de projeto onde faria sentido: landing e app de IA (thinking-loader), não auth nem settings.

## Alternativas
Arc UI (MCP remoto read-only, free MIT com fonte aberto), Space UI (Pro com MCP, mas licença e fonte documentados), Componentry (grátis, MIT).

## Fontes (consultadas em 2026-12-02)
- https://useplanes.com/, /about, /terms, /llms.txt, /components/mcp, /components/installation, /r/registry.json, /r/cover-flow.json, /r/segmented-control.json
- https://github.com/shadcn-ui/ui/pull/11950
- https://ui.shadcn.com/docs/mcp
- https://registry.npmjs.org/@useplanes%2Fcli
- gh api users/ashishgogula; gh search repos "useplanes"
- WebSearch: "usplanes.com", "Planes UI components MCP ..."
- insta-repos/transcricao.md
