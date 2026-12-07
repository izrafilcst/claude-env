# Componentry

Consulta: 2026-12-02. Reel: "Make Your UI Feel Expensive" (@sahni.ai), resumo da Meta AI. Somente leitura (gh api, WebFetch, WebSearch, curl só para HEAD e leitura de metadados npm). Nada clonado, instalado ou executado. Testada: não.

## Resumo
Registry no estilo shadcn de componentes React animados (Tailwind, Framer Motion, muito WebGL e shaders), copy-paste, gratuito, de um único mantenedor (Harsh Jadhav, harshjdhv). Foco em hero, portfólio e landing. Não serve de base para dashboard.

## Status
[CONFIRMADO] 2026-12-02, https://componentry.dev. Ressalva: a existência e o dono estão confirmados por GitHub, redirects e diretório do shadcn. O conteúdo do site em si NÃO foi lido: WebFetch estourou 30 s duas vezes e o `curl` no apex dá timeout daqui. Tudo que a ficha afirma sobre o produto vem do README e do código do repo.

## Existe? Quem mantém? Domínio é o oficial?
- Repo `harshjdhv/componentry`, campo homepage = `https://componentry.dev`, README linka `componentry.dev` (gh api, 2026-12-02).
- Dono: conta pessoal `harshjdhv` (Harsh Jadhav, blog harshjdhv.com, twitter harshjdhv; gh api users).
- DNS: `componentry.dev` e `www.componentry.dev` resolvem para Vercel. `www.componentry.dev` responde 307 para `https://componentry.dev/`. `www.componentry.fun/r/magnetic-dock.json` responde 301 para `https://componentry.dev/r/magnetic-dock.json` (header `server: Vercel`). Ou seja, `.fun` é o domínio antigo e `.dev` é o canônico.
- O diretório oficial do shadcn (https://ui.shadcn.com/r/registries.json) ainda lista `@componentry` com homepage `componentry.fun` (desatualizado, redireciona).
- Nome npm `componentry` pertence a outro projeto (crystal-ball/componentry, 7.2.0). Não confundir. O Componentry do Reel não distribui por npm, só por registry.
- Contas e redes: README aponta twitter.com/harshjdhv, igual ao campo do perfil GitHub. Sem página npm própria.

## Licença e uso comercial
MIT (metadados). Uso comercial permitido mantendo o aviso de copyright. README: "Open source. Free forever." Dependências de terceiros dos componentes (gsap, lenis, three, @paper-design/shaders-react) têm licenças próprias que NÃO conferi: [NÃO VERIFICADO].

## Preço
Grátis segundo o README. Se o site tem plano pago: [NÃO VERIFICADO] (site não lido).

## Estrelas e data
676 estrelas, MIT, criado 2025-12-24 (fonte: _metadados-2026-12-02.md).

## Última atividade e release
Último push 2026-11-27, sem release (_metadados-2026-12-02.md). O registry serve o que estiver publicado no momento, sem versão fixa.

## Como instala e compatibilidade
- CLI shadcn: `npx shadcn@latest add @componentry/magnetic-dock` (README, 2026-12-02). Copia o código para o projeto.
- Registry com 57 arquivos JSON em `apps/web/public/r/` (contagem da árvore do repo).
- Versões exigidas por componente: não documentadas no README. O monorepo usa React ^19.2.1, Tailwind ^4.1.11, framer-motion ^12, three ^0.182, @react-three/fiber ^9.5, gsap, lenis (packages/ui/package.json). São as versões do repo, não requisito declarado. Next.js: [NÃO VERIFICADO].
- Node 20+ e pnpm 10+ só valem para desenvolver o repo.

## Custo de performance
- Bundle: a doc não informa [NÃO VERIFICADO].
- Por grep nos 63 `.tsx` de `packages/ui/src/components`: 26 usam WebGL, three, @react-three ou shaders. Há `webgl-error-boundary.tsx` (fallback de erro, conteúdo só vi o início).
- Vários canvases WebGL na mesma página são risco em celular simples. Sem medição, Core Web Vitals não medidos.

## Acessibilidade
Por grep, não é auditoria.
- 23 de 63 arquivos citam reduced-motion (useReducedMotion ou media query). Entre os 26 com WebGL/shader, só 11 citam; sem citar: animated-gradient, hero-geometric, liquid-chrome, webgl-liquid, matrix-rain, pixel-canvas, closing-plasma, ripple-transition, dither-gradient, dither-prism-hero, dithered-logo, image-ripple-effect, infinite-image-field, cursor-driven-particle-typography.
- `globals.css` do pacote não tem regra global de reduced-motion.
- 39 de 63 arquivos têm algum aria, role, tabIndex, onKeyDown ou focus-visible (121 ocorrências). Efeitos decorativos sem nenhum: precisam de `aria-hidden` feito por você.
- O README admite: "Validate accessibility in your application".
- NÃO consegui confirmar: contraste, leitor de tela, ordem de foco real, comportamento em reduced-motion dos 15 componentes acima.

## Riscos
- Domínio do site não lido nesta consulta (ver Status).
- `signature.tsx` tem URL de fallback `https://www.componentry.fun/LastoriaBoldRegular.otf` para a fonte, usada se os caminhos locais falharem. Domínio legado que depende de redirect.
- `github-calendar.tsx` envia o username a `github-contributions-api.jogruber.de` (terceiro).
- `mac-keyboard.tsx` faz fetch de um arquivo de som (`soundSrc`).
- Mantenedor único, repo de 11 meses, sem release e sem versionamento do registry.
- Copy-paste: a manutenção do código copiado passa a ser sua.

## Faz o que o Reel promete?
Reel (insta-repos/transcricao.md): liquid-glass, image ripples, particle typography, cinematic scroll, 3D stacks, WebGL interativo; melhor para hero, portfólio, landing. Sim, por inventário: liquid-glass-carousel, image-ripple-effect, cursor-driven-particle-typography, scroll-choreography, spiral-3d-slider, layered-stack, webgl-liquid, hero-geometric, dither-prism-hero. Qualidade visual não avaliada.

## Veredito
**Usar isolado.** Serve para landing, portfólio e hero de produto, um efeito por página. Evitar em dashboard, auth e settings. Para app de IA, só como vitrine.

## Alternativas
Skecher UI (menos WebGL, mas sem licença), Space UI (free tier), Arc UI (free MIT, melhor a11y por grep). Ver as outras fichas.

## Fontes (todas consultadas em 2026-12-02)
- https://github.com/harshjdhv/componentry (README, packages/ui, árvore)
- https://api.github.com/users/harshjdhv
- https://ui.shadcn.com/r/registries.json
- HEAD em https://www.componentry.fun/r/magnetic-dock.json e https://www.componentry.dev
- https://registry.npmjs.org/componentry
- knowledge/repos/_metadados-2026-12-02.md
- insta-repos/transcricao.md
