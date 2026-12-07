# impeccable

Consulta em 2026-12-02. Fonte primária: a skill instalada em `~/.claude/skills/impeccable` (SKILL.md local e arquivos que ela carrega), comparada com o repo via `gh api`. Nada executado.

## Resumo

Skill de design front-end com 24 comandos, um deles alias descontinuado (shape, critique, audit, polish, bolder, quieter, typeset, layout, harden, live e outros), contexto do projeto em `PRODUCT.md` e `DESIGN.md`, e um detector determinístico de "slop" visual (62 regras segundo o README, sem LLM). Funciona melhor em interface que já existe, mas também constrói páginas novas. Aqui está instalada na versão 4.8.0; o repo está na 4.13.0.

## Status

[CONFIRMADO] 2026-12-02, https://github.com/pbakaus/impeccable.

## Licença e termos

Apache-2.0 (metadados). `NOTICE.md` do repo declara conteúdo derivado: as referências `ios.md` e `android.md` vêm de `ehmo/platform-design-skills` (MIT) e a extensão de navegador traz fontes com licença própria (Albert Sans, OFL 1.1). [SÍNTESE] Apache-2.0 permite uso comercial; ao redistribuir é preciso manter a licença e o NOTICE.

## Estrelas e data

120.745 estrelas (total em 2026-12-02, metadados). Criado em 2025-11-16, o mais antigo do grupo. O Reel mostrava 28 mil. [SÍNTESE] Provavelmente o ganho do mês (hipótese).

## Última atividade e release

Último push 2026-12-02 (metadados), commit 3add552. Release `skill-v4.13.0` de 2026-12-01 (metadados). `gh api repos/pbakaus/impeccable/releases` em 2026-12-02 também lista `engine-v0.1.34` e `cli-v4.13.0`, ambos de 2026-12-01. 67 issues abertas.

Comparação local contra o repo:

| Item | Local | Repo |
|---|---|---|
| Skill (`SKILL.md`) | 4.8.0, arquivos de 2026-11-02 | 4.13.0 |
| Engine (`scripts/VERSION`) | 0.1.18 (release de 2026-10-26) | 0.1.34 (`ENGINE_VERSION`) |
| Descrição da skill | cerca de 700 caracteres | versão curta ("Use to design, redesign, critique, audit, polish or animate a frontend...") |
| Comandos novos no repo | não existem | `foundations`, `shot` (captura de tela pelo próprio engine) |

O `SKILL.md` do repo (`.claude/skills/impeccable/SKILL.md`, 12.679 bytes) difere do local (12.042 bytes) em 90 linhas de diff. Estrutura e comandos são os mesmos; mudam textos, descrição e itens novos.

## Preço

Não se aplica (código aberto). Existe extensão de navegador na Chrome Web Store e site de docs (impeccable.style); preço, se houver: [NÃO VERIFICADO].

## Instalação

Já instalado nesta máquina como skill de usuário (`~/.claude/skills/impeccable`, não é plugin e não está no `environment.json`). Comando oficial do README: `npx impeccable install` (detecta as ferramentas e oferece o hook de design). Atualizar: `npx impeccable update` (testada: não).

## O que lê, o que escreve, acessos de rede e permissões

Lido por inteiro: `SKILL.md` local, `scripts/impeccable` (launcher em shell, 11 KB), `engine-checksums.txt`, `VERSION`, `reference/hooks.md`, `reference/routing.md`, parte de `reference/live.md`, `live-setup.md` e `craft-floor.md`. Os 40 arquivos de `reference/` somam 411 KB e não foram todos lidos. O binário do engine não foi decompilado nem executado. Lido via `gh api`: README, `NOTICE.md`, trechos de busca por `telemetry` e `update-check` no código Rust.

**Engine nativo.** A skill local não traz pasta `bin/`. O launcher procura, nesta ordem: `$IMPECCABLE_BIN`, binário irmão, `~/.impeccable/bin/impeccable`, cache por versão em `~/.impeccable/bin/<versão>/`, `impeccable` no PATH. Se nada servir, baixa `https://github.com/pbakaus/impeccable/releases/download/engine-v<versão>/impeccable-<os>-<arch>` e confere o SHA-256 contra `engine-checksums.txt` da própria skill (falha fechada: sem checksum ou sem ferramenta de hash, recusa). Verificação feita aqui, só com `sha256sum` (hash, sem executar):

- `~/.impeccable/bin/0.1.18/impeccable` (21.984.304 bytes) tem SHA-256 `736ed785...f648`. Confere com a linha `0.1.18 impeccable-linux-x64` do `engine-checksums.txt` local e com o digest que o GitHub publica para o asset do release `engine-v0.1.18` (`gh api`, 2026-12-02). Tem carimbo `.verified`.
- `~/.impeccable/bin/0.1.5/impeccable` (SHA-256 `cf5231a4...7f19`, arquivo de 2026-11-26, sem carimbo `.verified`) também confere com o digest publicado do release `engine-v0.1.5` (2026-09-08). Não é a versão que a skill atual fixa (0.1.18); veio de outra instalação ou versão antiga.
- Limite: o digest do GitHub e o `engine-checksums.txt` vêm do mesmo publicador. Provam que o arquivo é o release, não que o release seja inofensivo. O código-fonte do engine (Rust, pasta `crates/`) não foi auditado.

**Cada sessão.** O Setup manda rodar `impeccable context` uma vez por sessão: carrega `PRODUCT.md`, `DESIGN.md`, o brief da superfície e guia de plataforma nativa. Escreve `.impeccable/` no projeto (config, diário de sessões live, sementes de perguntas) e `~/.impeccable/` (`seed-salt`, `update-check.json`, `staleness-check.json`; este último guarda caminhos de projetos). Os arquivos `update-check.json` e `staleness-check.json` existem aqui (gravados em 2026-11-16), então ao menos a checagem de versão já rodou.

**Rede.** (1) Download do engine, acima. (2) Segundo o README atual: ao iniciar um design novo a skill busca um conjunto de "direções visuais" no catálogo de impeccable.style; com telemetria ligada registra de forma anônima quais direções foram mostradas e qual foi escolhida; telemetria desligada pula o catálogo e a checagem diária de atualização. Padrão: ligada, com pergunta única na instalação. Desligar: `npx impeccable telemetry off`, `DO_NOT_TRACK=1`, `IMPECCABLE_NO_TELEMETRY` ou `"telemetry": false` em `.impeccable/config.json`. README: nome do projeto, arquivos, código e `PRODUCT.md` nunca são enviados; lista completa em https://impeccable.style/privacy (página não lida). Se a versão local 4.8.0 faz o mesmo: [NÃO VERIFICADO].

**Hook de design.** PostToolUse em edições de arquivos de UI e passada profunda no Stop. Não está instalado no escopo de usuário aqui (nenhuma menção a impeccable no `settings.json` do usuário); escopo de projeto não verificado. Com o hook ligado, o launcher roda a cada edição.

**Modo live.** Sobe um helper HTTP local (CSP documenta `http://localhost:8400`), injeta `live.js` na página do dev server, pode propor patch da CSP de desenvolvimento (com consentimento) e fica num laço de polling longo. Aceitar uma variante grava no código-fonte. O README avisa que aplicar edições de texto roda o script opcional `impeccable:manual-edit-validate` do `package.json` com as suas permissões: revise antes de usar em repo desconhecido.

**Contexto.** `SKILL.md` local: 12 KB (cerca de 3 mil tokens, estimativa caracteres/4) quando dispara. A descrição fica sempre na lista de skills. Cada comando carrega 1 a 3 referências: `new-work.md` 63 KB (cerca de 16 mil tokens), `critique.md` 46 KB, `live.md` 37 KB, `document.md` 27 KB. `craft-floor.md` é lido antes de qualquer edição de UI. [SÍNTESE] É uma das skills mais caras em contexto do conjunto.

## Riscos

- Defasagem: skill 4.8.0 contra 4.13.0 e engine 0.1.18 contra 0.1.34, com cadência de engine de cerca de 16 versões em 5 semanas.
- Binário nativo de 22 MB executado a cada sessão, fora do controle de plugin do Claude Code.
- Telemetria e catálogo remoto ligados por padrão nas versões novas.
- Modo live: servidor local, injeção de script, CSP e script do projeto rodando.
- Colisão de gatilhos com `hallmark`, `frontend-design`, `ui-ux-pro-max` e `design:*` (descrição cobre design, redesign, critique, audit, polish) [SÍNTESE].
- Projeto de ritmo muito rápido (vários commits por dia) e mantido principalmente por uma pessoa (Paul Bakaus): mudanças de comportamento entre versões menores.

## Faz o que o Reel promete?

Sim. O Reel diz "revisar o design antes de publicar... espaçamento torto, quebra de hierarquia, tipo um QA de design". Real: `critique` (revisão de UX pontuada por heurísticas), `audit` (acessibilidade, performance, tema e responsivo, achados de P0 a P3), `polish` (passada final antes de publicar) e `layout` (espaço, ritmo, hierarquia), mais o detector de 62 regras. Ressalva: o detector mecânico pega padrões (texto em gradiente, sombra de brilho, contraste, fonte repetida); a parte de hierarquia e ritmo depende do modelo. Também faz bem mais que revisar: constrói e redesenha interface.

## Veredito

**instalar** (já instalado: manter). Justificativa: Apache-2.0, mantido, e os dois binários em cache batem com os digests publicados. Ações: atualizar para 4.13.0 (`npx impeccable update`, não testado), desligar a telemetria (`DO_NOT_TRACK=1`), não ligar o hook globalmente, e usar `live` só em repositório seu. Quando o `hallmark` for testado, escolha uma das duas como diretora visual padrão para evitar conflito.

## Alternativas

- `Nutlope/hallmark` (MIT, 64.823 estrelas nos metadados): ver `hallmark.md`.
- Plugin `frontend-design` e `ui-ux-pro-max`, ambos já instalados.
- Skills `design:design-critique` e `design:accessibility-review` do plugin `design`, disponíveis nesta máquina.
- Detector sem agente: `npx impeccable detect src/` (README; não testado).

## Fontes

- Local, 2026-12-02: `~/.claude/skills/impeccable/` (SKILL.md, `scripts/impeccable`, `scripts/engine-checksums.txt`, `scripts/VERSION`, `reference/*`), `~/.impeccable/bin/` (`sha256sum`).
- https://github.com/pbakaus/impeccable, README, `NOTICE.md`, `ENGINE_VERSION`, `.claude/skills/impeccable/SKILL.md`, commit 3add552; `gh api repos/pbakaus/impeccable/releases`, `.../releases/tags/engine-v0.1.18` e `engine-v0.1.5`; busca de código por `telemetry` e `update-check`; todos em 2026-12-02.
- Metadados: `knowledge/repos/_metadados-2026-12-02.md`.
- Reel: `insta-repos/transcricao.md`, item #3.
