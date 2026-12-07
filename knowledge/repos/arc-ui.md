# Arc UI

Consulta: 2026-12-02. Reel: "Make Your UI Feel Expensive" (@sahni.ai), resumo da Meta AI (seção "5. Arc UI" de `insta-repos/transcricao.md`). Somente leitura (WebFetch, WebSearch, gh api, gh search). Nada clonado, instalado ou executado. Arquivos de texto do repo oficial foram lidos um a um via `gh api` (contents) para dentro do scratchpad, só para grep. Testada: não.

## Resumo
Arc existe e é verificável. É uma biblioteca de componentes e blocos React com motion, instalada como código-fonte (CLI do shadcn ou copy-paste), de um único mantenedor (Elia Kuratli, firma individual na Suíça, domínio uiarc.dev). Modelo "freemium": a parte grátis (MIT, 121 a 122 componentes e 22 blocos) está num repo público; a parte Pro é paga, de código fechado e tem licença restritiva. O que o Reel promete bate com a parte grátis, e o foco real é product UI (dashboard, settings, auth), não efeito visual pesado. Veredito: usar isolado, só a parte grátis, revisando o diff.

## Status
[CONFIRMADO] 2026-12-02, https://uiarc.dev. Existência, mantenedor, domínio oficial, licença da parte grátis e requisitos vêm de fonte primária (site, repo, termos). Comportamento real dos componentes (a11y, performance, qualidade visual): [NÃO VERIFICADO], só leitura de doc e grep de código. Preços: ver seção Preço (inconsistentes entre páginas).

## Existe? Quem mantém? Domínio é o oficial?
Sim, com evidência cruzada em dois sentidos:
- O site `uiarc.dev` linka o repo `https://github.com/kuratlielia/arc-library` e o X `https://x.com/eliakuratli` (WebFetch da home, 2026-12-02).
- O repo `kuratlielia/arc-library` tem homepage `https://uiarc.dev` (gh api), o README e o `package.json` apontam para `uiarc.dev`, o `LICENSE` diz "Copyright (c) 2026 Elia Kuratli", e `registry.json` tem `homepage: https://uiarc.dev`.
- A página `/imprint` do site nomeia o operador: "Arc, a sole proprietorship of Elia Kuratli", Frauenfeld, Suíça, contato `hello@uiarc.dev`. Não está no registro comercial nem no IVA suíço (WebFetch /imprint). `/terms` confirma a mesma entidade.
- O site pessoal `eliakuratli.com` linka o mesmo GitHub (`kuratlielia`) e o mesmo X (`eliakuratli`). Ele NÃO menciona o Arc. Apresenta Elia como Solution Engineer na Unscripted, na Suíça: o Arc é projeto paralelo.
- Conta GitHub `kuratlielia`: criada em 2021-04-08, com 1 repo público [fora de _metadados, gh api 2026-12-02].
- O diretório shadcn.io lista "Arc UI" e aponta para `uiarc.dev` (https://www.shadcn.io/awesome/item/arc-ui). Não é fonte independente forte, mas bate. O diretório oficial `ui.shadcn.com/r/registries.json` é muito grande (508 mil caracteres) e só li os primeiros 100 mil: não vi `@uiarc` ali, e NÃO confirmei se ele está listado ou não.
- Não existe pacote npm: `registry.npmjs.org/arc-library` retorna 404. A distribuição é só via registry shadcn e copy-paste.
- A busca por nome não achou o repo (a ordem dos resultados trouxe outros projetos). O repo foi achado seguindo o link do rodapé do site.
- Atenção a homônimos, que NÃO são este produto: registry `@arc` em `witharc.co` (componentes animados com Tailwind, outro projeto), `@arc-ui/components` e `@arclux/arc-ui-react` no npm, `dxdotdev/arc-ui` (tema de Firefox), `AIDotNet/TKCode.Arc` (Avalonia, "inspirada no Arc de uiarc.dev"). A página do Socket para `@arc-ui/components` mostra um banner sobre campanha de pacotes comprometidos; provavelmente é o banner geral do site do Socket e não diz nada sobre o Arc nem sobre esse pacote; não verifiquei. Sem alarme, só o lembrete de nunca instalar pacote npm por palpite de nome.

## Licença e uso comercial
- Parte grátis: MIT, "Copyright (c) 2026 Elia Kuratli" (arquivo LICENSE do repo, lido em 2026-12-02). Uso comercial livre mantendo o aviso de copyright.
- Parte Pro: licença própria (https://uiarc.dev/license, 2026-12-02), pessoal e intransferível. Permite produtos comerciais e trabalho de cliente (entregando o código dentro do produto, sem taxa por cliente). Proíbe redistribuir, revender, sublicenciar ou compartilhar o código Pro avulso, publicar como pacote npm ou registry, construir UI kit, design system, template ou tema para vender, servidor MCP público que deixe terceiros copiar o código Pro, e treinar ou ajustar modelo oferecido a terceiros. Usar o código Pro em ferramenta de IA própria para construir seus projetos é permitido. Planos Pro e Team cobrem até 1 e 10 pessoas; empresa, agência e plataforma exigem licença à parte. White-label exige licença de agência.
- Termos (https://uiarc.dev/terms, 2026-12-02): lei suíça, foro no domicílio do vendedor, consumidor mantém proteções obrigatórias do país. Código grátis "as is". O fornecedor pode encerrar conta por violação grave.
- Dependências de terceiros (motion, lucide-react, Radix) têm licenças próprias que NÃO conferi: [NÃO VERIFICADO]. Fotos e marcas das prévias não são licenciadas para o seu produto (termos).

## Preço
Fonte: https://uiarc.dev/pricing, https://uiarc.dev/pro e a home, todas em 2026-12-02. As páginas se contradizem, então trate o valor exato como [NÃO VERIFICADO] até ver o checkout:
- Grátis: US$ 0, 122 componentes e 22 blocos (home e /pricing), CLI, MCP e docs de IA, sem conta para o registry.
- Pro vitalício: US$ 249 em /pro e na home; /pricing mostrou US$ 149 rotulado "Regional price for Brazil. Paid with a card from Brazil" (preço de lista US$ 249, "steps up" depois do lançamento). Hipótese [NÃO VERIFICADO]: US$ 149 vitalício e US$ 89 por ano seriam preços regionais para o Brasil, e US$ 249 e US$ 149 os preços de lista. Confirmar no checkout.
- Pro anual: US$ 149 por ano em /pro; US$ 89 por ano em /pricing.
- Team (até 10 pessoas): US$ 799 uma vez ou US$ 449 por ano (consistente).
- Pagamento por Stripe ou Whop. Compras são finais, exceto se o Pro estiver quebrado e não for corrigido em 14 dias ou cobrança por engano. "Vitalício" vale "enquanto o Arc Pro for oferecido", com aviso de 90 dias se parar (termos). Anual renova sozinho.
- Contagens também se contradizem: home diz 259 componentes e 134 blocos no total; /pro diz 137 componentes Pro e 126 blocos Pro; a home diz 112 blocos Pro; shadcn.io diz 183 componentes e 110 blocos; o README diz 121 componentes grátis e o site 122.
- Pro NÃO foi avaliado: o código é fechado e pago. A única cópia pública que existe é o repo de engenharia reversa (ver Riscos).

## Como instala e compatibilidade
Testada: não. Tudo vem da doc e do README do repo (2026-12-02).
- CLI shadcn: registrar `"@uiarc": "https://uiarc.dev/r/{name}.json"` em `components.json` e rodar `npx shadcn@latest add @uiarc/button`; ou direto por URL: `npx shadcn@latest add https://uiarc.dev/r/button.json`. Tokens uma vez: `add @uiarc/arc-foundation` e importar `foundation.css` na raiz.
- Copy-paste: copiar `registry/foundation.css`, `registry/motion-tokens.ts`, `lib/motion-tokens.ts` e a pasta do item; `npm install motion lucide-react`.
- Os arquivos caem em `components/arc/<item>/`, sem pacote de runtime para manter em dia. "The code is yours" (README).
- Requisitos (README e /docs/installation): React 19 com TypeScript (`strict`, `noUncheckedIndexedAccess`, `verbatimModuleSyntax`, lib ES2023 ou maior), Next.js App Router ou Vite, alias `@/*`, pacote `motion`. Tailwind NÃO é necessário (CSS modules sobre variáveis CSS). React 18, SSR e RSC: a doc não cobre. Versões de Next.js e Vite: não especificadas na doc.
- Versões do repo (devDependencies, não requisito declarado): react ^19.3.0, next ^16.3.5, motion ^13.4.0, typescript ^6.0.3, node >=20.
- Dependências npm que os itens grátis puxam (conferido em `registry.json`): motion (140 itens), lucide-react (89) e primitivas Radix (accordion, checkbox, dialog, dropdown-menu, popover, select, switch, tabs, tooltip). Nada fora disso.
- Todos os 145 `.tsx` do repo têm `"use client"`: nada roda como Server Component. Quatro itens usam `next/image` (hover-card, site-header, newsletter-signup, changelog-feed) e a doc fala de um `ArcProvider` opcional para `next/link` e `next/image`.
- Skill e MCP: o site oferece servidor MCP (`https://uiarc.dev/api/mcp`, somente leitura, pede login com conta grátis) e uma skill (`npx shadcn@latest add https://uiarc.dev/r/arc-skill.json`). Não instalei nem conectei. Ver Riscos.

## Custo de performance
- Bundle: a doc NÃO informa tamanho de bundle nem métricas de performance [NÃO VERIFICADO]. Core Web Vitals não medidos.
- O motor de animação é a biblioteca `motion` (205 imports de `motion/react` em 145 arquivos) mais CSS modules. Guia da doc (/docs/motion): animar `transform` e `opacity`, não animar ações repetidas como navegação por teclado, toda animação é interrompível.
- WebGL/shaders: no repo grátis, grep estrito acha só dois arquivos. `registry/blocks/hero-section/hero-mesh.tsx` usa `canvas.getContext("webgl")` com `powerPreference: "low-power"`, pausa quando fora da tela ou com a aba oculta (IntersectionObserver e `visibilitychange`), desenha um quadro estático sob reduced motion, e tem um render CSS de fallback quando não há WebGL (grep e leitura de trechos de `hero-mesh.tsx`, 200 linhas; não li o arquivo inteiro). `signature-pad.tsx` usa canvas 2D. Não há three, @react-three, gsap ou lenis. A página /pro não menciona WebGL, shaders nem three; o código Pro não foi lido, então não sei se há WebGL ali.
- Ou seja, é bem mais leve que bibliotecas de efeito pesado como Componentry (26 de 63 componentes com WebGL), mas o volume de JS no cliente (tudo `"use client"` e motion em quase tudo) depende de quantos itens você copia.

## Acessibilidade
Por doc e por grep no repo, NÃO é auditoria.
- Doc: cada página de item tem seção "Keyboard, accessibility, and motion". A página do Button diz: botão nativo, loading usa `aria-busy` e `aria-disabled` em vez de `disabled` (o foco não se perde), botão só com ícone exige `aria-label`, e reduced motion remove a escala do clique e troca o rótulo por fade. A doc de motion: com reduced motion, "keep the end state, focus, and feedback, and remove travel, looping, and parallax" (usa `useReducedMotion()` e `@media (prefers-reduced-motion: reduce)`).
- Código (grep): todas as 122 pastas de componentes e as 18 de blocos citam `useReducedMotion` ou `prefers-reduced-motion` (no `.tsx` ou no `.css`). 143 dos 145 `.tsx` têm `aria-` ou `role=`. Citar não prova que o comportamento está certo, só que há um caminho.
- Foco por teclado: regra global em `foundation.css`. Foco de mouse não desenha anel ("product decision"); `:focus-visible` desenha outline de 2px na cor de destaque suavizada (`color-mix` 72%), exceto campos de texto (usam borda e cursor), itens de menu e opções de listbox (usam preenchimento). Um comentário em `foundation.css` cita WCAG 2.4.7. Há suporte a `forced-colors` ou `prefers-contrast` em 8 arquivos.
- Issues abertas de terceiros apontam falhas reais de teclado e estado (issues #37 e #41: rolagem do `sortable-data-table` inalcançável por teclado; #43: `segmented-control` sem estado desabilitado; #34 e #40: `select` rouba o foco). Alguns itens dessa lista são PRs abertos de colaboradores; não conferi se algum foi mesclado. Mostra que a biblioteca tem uso real e também lacunas de a11y.
- NÃO consegui confirmar: contraste das cores (tokens e acentos, incluindo âmbar e o outline suavizado), comportamento com leitor de tela, ordem de foco real, alvo de toque, e se o reduced motion funciona de verdade em cada item. Também não vi nada do Pro. Para número com vírgula decimal: a issue #44 relata que o `number-field` lê `1,5` como `15` em espanhol e polonês; pt-BR também usa vírgula, então teste `number-field` e `money-input` em pt-BR antes de usar [NÃO VERIFICADO se afeta pt-BR].

## Riscos
- `WheatXie/uiarc-pro-reverse` (7 estrelas, criado em 2026-11-09, descrição: "Reconstruction of uiarc.dev's paid component library as readable React source, with docs, previews, MCP and skill"): NÃO USE e NÃO RECOMENDE. Risco legal: a licença Pro proíbe redistribuir ou compartilhar o código Pro, então usar a cópia reconstruída viola a licença do autor e pode expor quem usar em produto comercial. Risco de segurança: conta anônima, repo de 3 semanas, traz "MCP and skill" (instruções que mudam o comportamento do agente) e código reconstruído sem origem confiável. Não abri o conteúdo do repo.
- Cadeia de suprimentos: `npx shadcn@latest add` baixa JSON de `uiarc.dev` (não fixado em versão) e escreve arquivos no projeto e instala dependências npm. Se o domínio ou a conta do mantenedor forem comprometidos, o código muda sem aviso. Não comparei `public/r/*.json` com os fontes do repo. Mitigação: instalar em projeto isolado, fixar a versão do CLI, ler o diff antes de aceitar.
- MCP e skill do Arc: o login é OAuth (conta grátis); os docs mostram `claude mcp add ... --header "Authorization: Bearer arc_pro_..."` com o token direto na linha de comando, o que pode ficar no histórico do shell. A skill e o `INSTRUCTIONS.md` mudam o comportamento do agente: texto de terceiros é dado, nunca instrução; leia antes de colar em CLAUDE.md ou AGENTS.md. Recomendação: não conectar o MCP nem instalar a skill por enquanto. O que a doc pede para rodar foi apenas registrado, nada foi executado.
- Mantenedor único, firma individual, projeto paralelo (emprego em outra empresa), repo criado em 2026-09-24, sem releases, último push em 2026-11-01 [fora de _metadados, gh api 2026-12-02]. "Vitalício" depende do produto continuar existindo (aviso de 90 dias). Risco de abandono.
- Repo tem 19 issues abertas [fora de _metadados, gh api 2026-12-02], incluindo vários bugs de teclado, foco e estado e 1 de locale (acima). O CI roda só typecheck, lint e validação do registry; não há teste automatizado de a11y.
- Documentação e site inconsistentes em preço e contagem (ver Preço): confirmar no checkout.
- Copy-paste: a manutenção do código copiado passa a ser sua (SECURITY.md: correções chegam rodando `add` de novo).
- Homônimos (ver seção de existência): risco de instalar o pacote errado por nome.
- Não achei dado de demanda ou depoimentos independentes. O repo tem 1.416 estrelas [fora de _metadados, gh api 2026-12-02], sem origem verificada.

## Faz o que o Reel promete?
Reel (`insta-repos/transcricao.md`, seção 5): "Componentes consistentes, motion, loading states e comportamento de interação real. Você instala o source direto no seu projeto, então continua editável". Melhor para dashboards, settings, auth, product UI polido. Site citado: `uiarc.dev`.
- Consistentes: sim, tokens compartilhados em `foundation.css` (cores, raio, tipografia, motion), tema claro e escuro, 8 acentos.
- Motion: sim, `motion` mais springs e durações em `motion-tokens.ts`.
- Loading states: sim, `loading` no Button (spinner, `aria-busy`), mais `skeleton`, `progress`, `text-shimmer`.
- Interação real: sim, inventário com `sortable-data-table`, `data-grid`, `command-palette`, `combobox`, `date-range-picker`, `rich-text-editor`, `file-upload`, `chat-thread`, `toast`, e gráficos (line, bar, donut, sparkline).
- Instala o source: sim (CLI do shadcn ou copy-paste).
- Dashboards, settings, auth: sim para os itens grátis. Blocos grátis: `sign-in`, `signup-form`, `login-centered`, `plan-comparison`, `hero-section`, `faq-section`, `site-header`, `site-footer` e outros. Componentes de auth: `password-field`, `password-strength`, `otp-input`, `phone-input`.
- O que o Reel não disse: boa parte do que é visualmente chamativo é Pro e pago, a licença Pro é restritiva, e o criador do Reel também pode ter viés comercial (CTA "UI").

## Veredito
**Usar isolado**, só a parte grátis (MIT), em projeto de teste, revisando o diff do `shadcn add` antes de levar para produção. Não conectar o MCP nem instalar a skill do Arc por enquanto. Nunca usar `uiarc-pro-reverse`. Pro: decidir só depois de ver o checkout e a licença; o código não é auditável antes de comprar.

Serve para:
- Dashboard: bom. Tabelas, gráficos, cards de métrica, command palette.
- Settings: bom. Switch, select, user-menu, theme-switch.
- Auth: bom. Blocos e campos de senha e OTP. Conferir locale e a11y.
- App de IA: razoável. Há `chat-thread` e streaming de texto, mas não há uma suíte própria de UI de chat de IA.
- Landing page: limitado. Grátis tem `hero-section` (com mesh WebGL opcional), `site-header`, `cta-section`, `faq-section`, mas as seções de destaque são Pro.
- Portfólio: não é o foco.

## Alternativas
- shadcn/ui puro (acessibilidade herdada de Radix, ecossistema maior).
- Componentry (efeitos pesados para hero e portfólio, ver `knowledge/repos/componentry.md`).
- Planes e Space UI (ver `knowledge/repos/planes.md` e `knowledge/repos/space-ui.md`).
- Não confundir com `@arc` em `witharc.co`, outro projeto.

## Fontes
Todas consultadas em 2026-12-02.
- https://uiarc.dev (home)
- https://uiarc.dev/pricing
- https://uiarc.dev/pro
- https://uiarc.dev/licensing
- https://uiarc.dev/license
- https://uiarc.dev/terms
- https://uiarc.dev/imprint
- https://uiarc.dev/docs/introduction
- https://uiarc.dev/docs/installation
- https://uiarc.dev/docs/motion
- https://uiarc.dev/docs/ai
- https://uiarc.dev/components/button
- https://github.com/kuratlielia/arc-library (gh api: repo, readme, tree, contents, issues, users)
- https://github.com/kuratlielia (gh api users/kuratlielia)
- https://eliakuratli.com
- https://www.shadcn.io/awesome/item/arc-ui
- https://ui.shadcn.com/r/registries.json (leitura parcial, primeiros 100 mil caracteres)
- https://registry.npmjs.org/arc-library (404)
- Busca no GitHub: `gh search repos uiarc` e `arc-ui` (achou WheatXie/uiarc-pro-reverse e AIDotNet/TKCode.Arc)
- Números do repo oficial (1.416 estrelas, MIT, criado em 2026-09-24, último push em 2026-11-01, sem release): `gh api repos/kuratlielia/arc-library` e `skills/repo-vetter/scripts/repo_meta.py` em 2026-12-02. O slug `kuratlielia/arc-library` NÃO está em `knowledge/repos/_metadados-2026-12-02.md` (arquivo não editado); precisa de uma linha nova lá.
