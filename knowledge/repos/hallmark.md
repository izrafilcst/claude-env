# hallmark

Consulta em 2026-12-02. Método: somente leitura (`gh api`, grep em cópias baixadas para a pasta temporária da sessão, WebFetch). Nada clonado, instalado ou executado.

## Resumo

Skill de design para Claude Code, Codex, Cursor e OpenCode, feita pela Together AI e publicada por Nutlope (Hassan El Mghari). Impõe um "piso" de 16 regras duras, sorteia 3 temas de um catálogo de 50 e roda um linter (`sloplint`) para barrar os sinais de página "gerada por IA". Só atua em design novo, ou em design existente quando você nomeia `/hallmark redesign` ou `/hallmark audit`.

## Status

[CONFIRMADO] 2026-12-02, https://github.com/Nutlope/hallmark. O slug do Reel (`Nuttlope/hallmark`) NÃO EXISTE (metadados). Qualquer pessoa pode registrar esse nome (risco de typosquatting).

## Licença e termos

MIT (metadados). O arquivo `LICENSE` do repo confere com o README ("MIT. Use it, fork it, ship it"). Exceção: `skills/hallmark/scripts/photos.json` só lista URLs de fotos da Wikimedia Commons, e cada foto mantém a própria licença (CC0, domínio público, CC BY, CC BY-SA). A skill manda creditar cada foto usada na página.

## Estrelas e data

64.823 estrelas (total em 2026-12-02, metadados). Criado em 2026-04-27. O Reel mostrava 24 mil. [SÍNTESE] O Reel diz "mais cresceram esse mês", então provavelmente mostrava o ganho do mês, não o total (hipótese, não verificada).

## Última atividade e release

Último push 2026-11-11 (metadados), commit 04977e1 ("ci: run every test file in one step"). Sem release publicada. A versão está só nos arquivos: `package.json` e `SKILL.md` dizem 2.0.0. 60 issues abertas (`gh api repos/Nutlope/hallmark`, 2026-12-02). Três issues abertas são sobre o gerador de imagens (#154, #155, #157: formato de resposta e PNG).

## Preço

Não se aplica (código aberto). Geração de imagem é opcional e usa sua própria chave da Together AI (`TOGETHER_API_KEY`), cobrada por eles. Preço dessa API: [NÃO VERIFICADO].

## Instalação

Comandos do README (testada: não):

- `npx skills add nutlope/hallmark -g` (Node 18 ou superior; sem `-g` instala só no projeto atual). Cai em `~/.claude/skills/hallmark`.
- Como plugin: `/plugin marketplace add nutlope/hallmark` e depois `/plugin install hallmark@hallmark`.
- Opcionais: `node skills/hallmark/scripts/install-hook.mjs` (grava um hook no `settings.json`) e `npm i -g puppeteer-core` (checagem em navegador real).

O repo pesa cerca de 233 MB segundo `gh api` (tamanho em KB: 233523), quase tudo imagens do site e de screenshots. Instalar pelo marketplace clona isso inteiro [SÍNTESE, não testado].

## O que lê, o que escreve, acessos de rede e permissões

Lido por inteiro: `SKILL.md` (18.239 bytes), `install.mjs`, `install-hook.mjs`, `lint-hook.mjs`, `imagegen.mjs`, `package.json`. Lido só por grep (padrões de rede, exec e escrita): `capture.mjs`, `picture.mjs`, `theme.mjs`, `sloplint.mjs` (231 KB), `sloplint-render.mjs` (100 KB), `refcheck.mjs`. Não houve leitura linha a linha desses seis.

- Lê: o projeto (package.json, Tailwind, fontes, paleta, `design.md`). O passo 0 também manda "capturar o produto": uma URL, um dev server rodando ou um projeto que sobe com um comando. Isso pode levar o agente a iniciar o seu dev server.
- Escreve no projeto: `.hallmark/` (log, `preflight.json`, `salt`, cache de imagens, screenshots, `compare.html`) e a página gerada, com o carimbo no primeiro comentário do CSS.
- Escreve fora do projeto: `install.mjs` copia a skill para `~/.claude/skills/hallmark` (e pastas de Codex e OpenCode) e apaga o destino antigo antes (`rmSync`). `install-hook.mjs` edita `~/.claude/settings.json` (`--global`) ou `./.claude/settings.json`, com escrita atômica.
- Hook opcional (`lint-hook.mjs`): PostToolUse em Write, Edit e MultiEdit, timeout de 10 s, só avisa e nunca bloqueia, só age em arquivos com carimbo Hallmark ou em projeto com `.hallmark`.
- Rede:
  - `theme.mjs photos --save` baixa fotos só de `https://upload.wikimedia.org/` (o código rejeita outros hosts), com User-Agent identificado.
  - `imagegen.mjs` faz POST em `https://api.together.xyz/v1/images/generations` somente se `TOGETHER_API_KEY` existir; envia o texto do prompt. Sem chave, não faz nada.
  - Nenhum outro acesso de rede achado por grep em `fetch(`, `https.request` e `child_process`. `capture.mjs` conecta no DevTools local (`127.0.0.1`) e roda `npm root -g` para achar o puppeteer.
- Contexto: 18 KB de SKILL.md (cerca de 4,6 mil tokens, estimativa de caracteres/4) quando a skill dispara, mais `references/` (layout, anatomy, imagery, craft, um gênero, um tema, gates). O próprio SKILL.md diz que carregar mais que o necessário é "o maior custo evitável".

## Riscos

- Typosquatting: `Nuttlope/hallmark` e variantes não existem hoje. Copie o slug só deste documento (`Nutlope/hallmark`).
- Conflito de gatilho: o `description` dispara em "build or design something new". Nesta máquina já há `impeccable`, `frontend-design`, `ui-ux-pro-max` e skills `design:*`. Duas skills de direção visual no mesmo pedido podem se contradizer [SÍNTESE].
- `npm i -g puppeteer-core` é instalação global de pacote npm, feita por você ou pelo agente. Prefira instalar local ao projeto de teste.
- O hook edita o `settings.json` do usuário se usado com `--global`.
- Chave da Together AI e prompts de imagem saem da máquina, só se você optar.
- Gerador de imagem com bugs abertos (issues #154, #155) no momento da consulta.
- Eficácia contra "cara de IA" não testada: o linter é heurístico (regex sobre CSS e HTML).

## Faz o que o Reel promete?

Em grande parte, sim, no nível do código lido. O Reel promete acabar com o "design com cara de IA" e cita três sinais:

- Gradiente roxo genérico: o Piso, regra 11, proíbe gradiente roxo para azul, e o `sloplint` detecta `purple-to-blue` e `purple-to-pink` em CSS e em classes Tailwind.
- Frase tipo "Unlock Your Potential" com emoji de brilho: o linter de jargão inclui `unlock`, `unleash`, `elevate`, `seamless` e outros, e o Piso proíbe emoji como ícone. A frase exata do Reel não aparece no código que li.
- Layout igual ao de todo mundo: `theme.mjs deal` sorteia 3 de 50 temas e `draw` sorteia a anatomia da página, com log para não repetir.

"Acabar" é exagero de marketing: o resultado depende do modelo e do linter. Teste prático: [NÃO VERIFICADO].

## Veredito

**instalar isolado.** Instale só no escopo de projeto de um repo de teste (sem `-g`), sem o hook, sem chave da Together AI e sem `puppeteer-core` global. Justificativa: licença MIT, dono real (Together AI), código legível e sem rede além de Wikimedia e Together (opcional). Mas dispara sozinha em qualquer pedido de design novo, colide com as skills de design já instaladas, e a eficácia não foi medida. Promova para global só se o teste superar o `impeccable` que já está aqui.

## Alternativas

- `pbakaus/impeccable` (Apache-2.0, 120.745 estrelas nos metadados). Já instalado, ver `impeccable.md`. Foca em revisar e refinar design existente, com detector determinístico.
- Plugin oficial `frontend-design` (já instalado aqui, v1.1.1 segundo o registro local de plugins).
- `ui-ux-pro-max` (já instalado aqui).
- O README do Hallmark cita como inspirações: taste-skill, Open Design, Kami, huashu-design e skills de Emil Kowalski. Não verificadas.

## Fontes

- https://github.com/Nutlope/hallmark, README, SKILL.md, scripts, `package.json`, issues, commit 04977e1, lidos via `gh api` em 2026-12-02.
- https://github.com/Nutlope/hallmark/blob/main/skills/hallmark/scripts/imagegen.mjs (endpoint Together), 2026-12-02.
- https://www.usehallmark.com/ (homepage declarada, não consultada).
- Metadados: `knowledge/repos/_metadados-2026-12-02.md`.
- Reel: `insta-repos/transcricao.md`, item #5.
