# Skecher UI

Consulta: 2026-12-02. Reel: "Make Your UI Feel Expensive" (@sahni.ai), resumo da Meta AI. Somente leitura. Nada clonado, instalado ou executado. Testada: não.

## Resumo
Registry shadcn de 34 componentes de motion (Motion; alguns com three, shaders ou canvas), de um autor individual (Sandeep Singh, conta `CoDesign-Spa27`). O repo NÃO tem licença. Isso pesa mais que qualquer ponto técnico: sem licença não há permissão formal de uso comercial.

## Status
[CONFIRMADO] 2026-12-02, https://skecher-ui.com (responde via WebFetch). Existência, dono e domínio confirmados nos dois sentidos.

## Existe? Quem mantém? Domínio é o oficial?
- Site: rodapé leva a `github.com/CoDesign-Spa27/skecher-ui`. Repo: homepage = `https://skecher-ui.com`. O site não nomeia o mantenedor.
- Perfil `CoDesign-Spa27` (gh api users): Sandeep Singh, bio "putting design and taste to tsx with skecher-ui.com", blog sandeepsingh.me, twitter `roohbuilds`, company Renesis.
- Site mostra 48 estrelas e "25+ componentes"; o repo tem 57 estrelas (metadados) e 34 arquivos em `components/ui-components`. O site está desatualizado.
- npm: pacote `skecher-ui` não existe. Distribuição só por registry.

## Licença e uso comercial
- Sem licença no GitHub (_metadados-2026-12-02.md, flag `sem-licenca-clara`). Confirmei na árvore do repo (307 arquivos): nenhum LICENSE, COPYING ou similar.
- O README diz "Skecher UI is open source. See the repository license for details", mas não há licença para ver. O site diz que você "own outright" os componentes e que é open source. Isso é texto de marketing, não licença.
- O que significa: sem licença expressa, vale o direito autoral padrão, ou seja, todos os direitos reservados ao autor. Código público no GitHub pode ser lido e (pelos termos do GitHub) forkado dentro do GitHub, mas copiar, modificar, redistribuir e usar em produto de terceiros exige permissão. Para uso comercial (cliente, SaaS, produto próprio) não há permissão escrita. Risco real é baixo se o autor nunca reclamar, mas você não tem direito, e qualquer cliente ou empresa que faça auditoria de licenças vai barrar.
- Saída prática: abrir issue pedindo licença MIT ao autor e só usar comercialmente depois de existir o arquivo LICENSE (ou resposta escrita). Até lá: estudo, protótipo descartável e portfólio pessoal com risco que você aceita.
- Segundo problema de licença: 4 componentes (ai-chat-box, gooey-toolbar, deployment-process, liquid-glass-social) importam ícones `nucleo-*`, produto comercial (nucleoapp.com). Os pacotes npm vêm sem campo de licença. Pelos termos do Nucleo (https://nucleoapp.com/license, resumo do WebFetch): licença paga, redistribuição só nos limites do contrato (até 100 ícones em fonte pública). Instalar esses componentes não te dá licença do Nucleo.

## Preço
Não informado no site (WebFetch, 2026-12-02). Na prática, gratuito, mas sem licença (ver acima). Patrocinador de analytics citado no site: Tracwell.

## Estrelas e data
57 estrelas, licença nenhuma, criado 2026-04-10 (_metadados-2026-12-02.md).

## Última atividade e release
Último push 2026-12-01, sem release (_metadados-2026-12-02.md).

## Como instala e compatibilidade
- Site: `npx shadcn@latest add CoDesign-Spa27/skecher-ui/apple-mail-tabs`. README: `bunx --bun shadcn@latest add CoDesign-Spa27/skecher-ui/sliding-panel`, e recomenda `--dry-run` para ver os arquivos antes. Use o dry-run.
- Instala direto do GitHub; qual ref (branch ou commit) o CLI lê: [NÃO VERIFICADO]. Sem versão fixa, o conteúdo pode mudar entre duas instalações.
- Compatibilidade: o site cita só "React e shadcn CLI". Versões exigidas não documentadas. O site do repo usa React ^19.3.1, Next 15.5.9, motion ^12.43.0 (versões de desenvolvimento, não requisito). `registry.json`: quase todos dependem só de `motion`; `three` em ai-orb e liquid-morphology-slideshow; `@paper-design/shaders-react` em dither-credit-card; `@number-flow/react` em alguns. Dois componentes importam `next/navigation` e `next/image` (exigem Next). Tailwind: [NÃO VERIFICADO].

## Custo de performance
- Bundle: não informado [NÃO VERIFICADO].
- WebGL: ai-orb e liquid-morphology-slideshow (three, `WebGLRenderer`). Shader: dither-credit-card (paper-design). Canvas 2D: halftone-area-chart, deployment-process. O resto é Motion/DOM.
- ai-orb liga `interactive` só com ponteiro fino e sem reduced-motion (lido no código). Celular simples: orb e slideshow são os riscos. Sem medição, Core Web Vitals não medidos.

## Acessibilidade
Por grep nos 34 componentes, não é auditoria.
- 29 de 34 citam reduced-motion. Sem citar: magazine-scroller, liquid-glass-social, gooey-toolbar, text-morphing, streaming-text.
- 31 de 34 têm aria, role, tabIndex, onKeyDown ou focus-visible (261 ocorrências).
- `registry.json` anuncia "reduced-motion support" em itens como cookie-consent e 3d-wheel-carousel (alegação do autor, não testada).
- CSS global só trata a transição de um blur em reduced-motion.
- NÃO confirmei: contraste, leitor de tela, ordem de foco real, comportamento dos 5 sem reduced-motion.

## Riscos
- Sem licença (principal). Ícones Nucleo pagos em 4 componentes.
- Instalação do GitHub sem pin; usar `--dry-run` e revisar o diff.
- Autor único, repo de 8 meses, sem release.
- Nos componentes não achei fetch, XHR nem `dangerouslySetInnerHTML` (grep). O site tem analytics (Vercel Analytics, Plausible, tracwell no `package.json`); isso é do site, não dos componentes.
- O repo tem `AGENTS.md`, `PRODUCT.md` e `design-file.md`: dados, não lidos nem seguidos.

## Faz o que o Reel promete?
Reel: morphing navigation, gooey toolbars, liquid-glass, texto animado, interações de imagem, AI chat UI, motion controls; melhor para microinterações. Sim, por inventário: expandable-mobile-nav, morph-menu, morphing-action-dock, gooey-toolbar, gooey-tooltip, gooey-chip-filter, liquid-glass-social, glitch-typewriter, text-morphing, scroll-reveal-text, image-glide, ai-chat-box, ai-orb, spring-slider. Qualidade não avaliada.

## Veredito
**Usar isolado**, só para estudo, protótipo e portfólio pessoal. Para landing de cliente, SaaS ou qualquer uso comercial: **evitar até existir licença**. Serve melhor como inspiração de microinterações (portfólio, landing).

## Alternativas
Arc UI (MIT, reduced-motion em tudo por grep), Space UI free tier (MIT), Componentry (MIT, efeitos de hero).

## Fontes (consultadas em 2026-12-02)
- https://skecher-ui.com
- https://github.com/CoDesign-Spa27/skecher-ui (README, package.json, registry.json, components/ui-components, árvore)
- gh api users/CoDesign-Spa27
- https://registry.npmjs.org/nucleo-ui-essential-fill-duo-18 (e fill-18, social-media)
- https://nucleoapp.com/license
- knowledge/repos/_metadados-2026-12-02.md
- insta-repos/transcricao.md
