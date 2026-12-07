# claude-seo

Consulta em 2026-12-07 (números do GitHub: 2026-12-02, de `_metadados-2026-12-02.md`). Método: `repo_meta.py` e `scan_repo.py` do `repo-vetter`, mais leitura pontual via `gh api`. Nada clonado, instalado ou executado.

## Resumo

Coleção de skills e subagentes de SEO para Claude Code, com extensões opcionais que ligam serviços externos (DataForSEO, Ahrefs, Firecrawl, Bing Webmaster e outros). O Reel o chama só de "claude-seo", sem owner; o repositório é de `AgriciDaniel`.

## Status

[CONFIRMADO] que existe e quem é o owner (2026-12-07): https://github.com/AgriciDaniel/claude-seo. O que ele promete fazer no Reel (auditoria completa em 10 a 15 minutos) é [NÃO VERIFICADO]: não rodei.

## Licença

MIT.

## Estrelas e data

34.147 estrelas em 2026-12-02 (Reel: 32.987). Criado em 2026-02-07. A flag `novo+muitas-estrelas` é sinal fraco neste ecossistema.

## Última atividade e release

Último push 2026-12-01. Release `v2.7.1` (2026-12-01).

## Instalação

O instalador (`install.sh`, e `install.ps1` no Windows) clona com `git clone --depth 1 --branch <tag>`, ou seja, fixa uma tag, o que é bom. Instalação testada: **não**. Os comandos exatos estão em `docs/INSTALLATION.md` do repo.

## O que lê, escreve, rede e permissões

- Escreve em **nível de usuário**: skills em `~/.claude/skills/seo*/`, subagentes em `~/.claude/agents/seo-*.md`, um launcher e um venv Python isolado em `~/.claude/skills/seo/.venv/`. Copia também a pasta `hooks/` (scripts shell e Python) para `~/.claude/skills/seo/hooks/`. Não vi o `install.sh` alterar o `settings.json`, mas não li todos os arquivos.
- As extensões têm instaladores próprios (`extensions/<nome>/install.sh`). Pelo README, guardam credenciais e registro de gasto do DataForSEO em `~/.config/claude-seo/` e registram servidores MCP em `~/.claude.json`.
- **O desinstalador remove só skills e agentes**: as credenciais, o registro de gasto e as entradas de MCP ficam. É preciso apagá-los à mão.
- Rede: o núcleo funciona sem chaves (Core Web Vitals viram estimativa de laboratório). Com extensões, chama DataForSEO, SE Ranking, Firecrawl, Moz, Bing, Google e PostHog MCP, com as suas chaves e possível gasto em dinheiro.
- Escaneei 80 de 633 arquivos (amostra por prioridade). Indícios: `subprocess` (16), `base64` (2) e cliente HTTP (50), esperados num conjunto de scripts de SEO. Não conferi cada um linha a linha.

## Riscos

- Superfície grande (633 arquivos, 90 de extensões) e muito código a revisar.
- Credenciais e entradas de MCP ficam no disco depois de desinstalar.
- Extensões geram gasto em APIs pagas.
- Instalação em nível de usuário mexe em `~/.claude`, que é compartilhado com todos os seus projetos.

## Faz o que o Reel promete?

Plausível pela estrutura (174 arquivos de skills, 20 subagentes, scripts), mas **não testado**. O "10 a 15 minutos" é afirmação do vídeo.

## Veredito

**instalar isolado.** Use só o núcleo, no escopo de projeto (`.claude/skills/` de um projeto de teste, copiando a partir de uma tag fixa), sem as extensões e sem o instalador de nível de usuário. Leia a pasta `hooks/` antes de ativar qualquer coisa. Antes de qualquer instalação em `~/.claude`, peça aprovação (decisão do usuário).

## Alternativas

Você já tem instalados `ecc:seo` e `marketing:seo-audit`. Compare o resultado de um deles com o do `claude-seo` em um site seu antes de adotar mais um pacote de SEO. `AgriciDaniel/claude-ads` (mesmo autor) e `zubair-trabzada/geo-seo-claude` cobrem GEO.

## Fontes

- https://github.com/AgriciDaniel/claude-seo (árvore, `install.sh`, `docs/INSTALLATION.md`, README), 2026-12-07.
- `knowledge/repos/_metadados-2026-12-02.md` (estrelas, licença, datas).
