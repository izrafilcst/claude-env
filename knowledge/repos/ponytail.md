# ponytail

Consulta em 2026-12-02. Fonte primária: a cópia instalada em `~/.claude/plugins/cache/ponytail/ponytail/5.3.3/` e o clone em `~/.claude/plugins/marketplaces/ponytail/`, comparados com o repo via `gh api`. Nada instalado ou executado por esta consulta.

## Resumo

Plugin do Claude Code que põe o agente em modo "dev sênior preguiçoso": menor mudança que resolve a tarefa, reuso antes de escrever, sem abstração não pedida, e uma linha final dizendo o que foi pulado e qual o risco. Funciona por hooks que injetam um conjunto de regras no início de toda sessão e em todo subagente.

## Status

[CONFIRMADO] 2026-12-02, https://github.com/DietrichGebert/ponytail. O slug do Reel (`DietrichGebbert/ponytail`, com dois b) NÃO EXISTE (metadados). O README alerta para instalar só de `DietrichGebert/ponytail` no GitHub ou `@dietrichgebert/ponytail` no npm.

## Licença e termos

MIT (metadados). `LICENSE` presente na cópia local e `package.json` declara MIT.

## Estrelas e data

203.435 estrelas (total em 2026-12-02, metadados). Criado em 2026-06-12. O Reel mostrava 26 mil. [SÍNTESE] Provavelmente o ganho do mês, já que o Reel fala em skills que "mais cresceram esse mês" (hipótese). Os 203 mil em cerca de 5,5 meses merecem desconfiança de rotina (flag `novo+muitas-estrelas`); autenticidade das estrelas: [NÃO VERIFICADO].

## Última atividade e release

Último push 2026-11-22 (metadados). Release v5.3.3 de 2026-10-29. A cópia instalada reporta versão 5.3.3, mas é o commit ebd8654 de 2026-11-22 (registro local `gitCommitSha`), ou seja, posterior à tag (a tag v5.3.3 aponta para o commit 7801d06, de 2026-10-29). O clone em `marketplaces/` está no mesmo commit, e o `main` do GitHub também (`gh api`, 2026-12-02). Comparação `diff -rq` entre cache e clone: única diferença é o marcador `.in_use`. 373 issues abertas (`gh api repos/DietrichGebert/ponytail`, 2026-12-02). Autor: conta criada em 2023-06-19, 3 repositórios públicos.

## Preço

Não se aplica (código aberto).

## Instalação

Já instalado nesta máquina como plugin `ponytail@ponytail`, escopo de usuário, instalado em 2026-12-02 (registro local `installed_plugins.json`). Comandos do README, em dois prompts separados: `/plugin marketplace add DietrichGebert/ponytail` e `/plugin install ponytail@ponytail`. Para remover: `scripts/uninstall.js` existe no repo (testada: não).

## O que lê, o que escreve, acessos de rede e permissões

Lidos por inteiro: `hooks/ponytail-activate.js`, `ponytail-instructions.js`, `ponytail-map.js`, `ponytail-subagent.js`, `ponytail-mode-tracker.js`, `ponytail-config.js`, `ponytail-runtime.js`, `skills/ponytail/SKILL.md`, os manifestos e `claude-codex-hooks.json`. Lidos só por trecho ou grep: `hooks/band/register.tsx`, `metrics.ts`, `ponytail-band-import.js`. Não lidos: `board.ts` (45 KB) e `logo.ts` (50 KB), que montam a página do painel.

**O que o hook injeta em toda sessão.** Em `SessionStart`, para `startup`, `resume`, `clear` e `compact` (timeout 15 s):

1. O corpo do `SKILL.md` filtrado para o nível ativo (padrão `full`), precedido de uma linha de cabeçalho com o nível. Medido na cópia local: 2.824 bytes (487 palavras) sem o frontmatter e sem as linhas dos outros níveis, mais cerca de 40 bytes de cabeçalho.
2. Um "mapa do código": nomes de funções, classes e exports de nível superior do projeto, uma linha por pasta, até 2.000 caracteres (`PONYTAIL_MAP_CHARS`; desliga com `PONYTAIL_MAP=0`). Roda `git ls-files` (ou percorre pastas) e lê até 64 KB de cada arquivo de código, até 4.000 arquivos, com limite de 3 s.
3. Uma vez só, um aviso de configurar a statusline, que instrui o modelo a oferecer editar o `settings.json`. O marcador `.ponytail-statusline-nudged` já existe aqui, então não repete.

**Custo de contexto.** Até cerca de 4,9 mil caracteres por início de sessão (regras mais mapa), aproximadamente 1,2 mil tokens (estimativa caracteres/4, [SÍNTESE]). Repete em `/clear`, `/resume` e na compactação. Em `SubagentStart` o hook injeta as mesmas regras (sem o mapa, cerca de 2,9 mil caracteres, 0,7 mil tokens) em todo subagente; esta própria sessão de pesquisa recebeu esse bloco, o que confirma o comportamento. `UserPromptSubmit` roda a cada prompt mas só emite texto para comandos `/ponytail` e para "stop ponytail" ou "normal mode". Mais as descrições das 6 skills na lista de skills (tamanho não medido).

**O que escreve (fora do projeto):**

- `~/.claude/.ponytail-active` e `~/.claude/ponytail-modes/<sha256 do caminho do projeto>` (nível ativo, por projeto).
- `~/.claude/.ponytail-statusline-nudged` e uma cópia de `ponytail-statusline.sh` em `~/.claude/`, atualizada a cada sessão se já existir.
- `~/.config/ponytail/config.json` só com `/ponytail default <nível>`.
- Painel ("band"), ligado por padrão: depois de cada turno grava uma linha por tarefa em `~/.config/ponytail/band/<projeto>.csv` e reconstrói `board.html` (custo, turnos, tempo, tokens, reuso, testes, mais o nome da tarefa, que vem da barra lateral ou do primeiro prompt). Aqui o registro mostra `ledger` e `sendNames` ligados e nenhum `webhookUrl` definido; existem CSVs de 3 projetos e o `board.html`, com permissão 600. Pasta 700.
- `/ponytail band import` lê os transcritos em `~/.claude/projects/` para preencher o painel.

**Rede.** Nenhuma por padrão (grep por `fetch`, `http`, `net` nos hooks e no módulo band). Exceção opcional: `webhookUrl` (aceita https, ou http só para local) envia a linha de cada turno em JSON, com token Bearer opcional guardado no chaveiro, e `sendNames` decide se o nome da tarefa vai junto. Vazio aqui. O painel abre com `xdg-open` e o módulo roda `git grep --untracked` e `grep` no transcrito.

## Riscos

- Typosquatting: `DietrichGebbert` não existe hoje e pode ser registrado por qualquer um. O README já avisa.
- Mudança de comportamento em todas as sessões e subagentes (estilo de resposta, tendência a escopo mínimo). Atrito possível com tarefas que pedem completude, embora a regra "nunca cortar validação, segurança, acessibilidade" mitigue.
- Dados locais: o CSV guarda o nome da tarefa (texto do seu prompt) em `~/.config/ponytail/`, fora do projeto e fora de qualquer `.gitignore`. Se alguém ligar o webhook, esses dados saem.
- O aviso de statusline é texto de plugin entrando no contexto com instrução ao modelo; aqui já foi consumido.
- Cadência alta de mudança (releases a cada poucas semanas, 373 issues abertas) e autor único.
- O módulo `band` usa a API de módulos do Claude Code (`$.fs`, `$.http`, `$.process`); a superfície de permissão dele depende do host, não do repo: [NÃO VERIFICADO].

## Faz o que o Reel promete?

Em essência, sim. O `SKILL.md` define o "dev sênior preguiçoso": escada de 6 degraus (precisa existir? já existe no código? biblioteca padrão? plataforma? dependência instalada? uma linha?), "o código mais curto que funciona", e a regra de nunca cortar validação e segurança. Sobre "de 266 linhas para 10": o número 266 não aparece no README nem em `benchmarks/`. O README dá o exemplo de um seletor de data, "335 linhas" sem a skill contra "10 linhas" com ela. Marque 266 como [NÃO VERIFICADO]. O README também afirma -53% de código, -41% de tempo, -26% de custo e -45% de tokens em 39 tarefas, 5 execuções cada, medidas pelo próprio autor: [NÃO VERIFICADO] por terceiros.

## Veredito

**instalar** (já instalado: manter). Justificativa: os hooks lidos fazem só o que declaram, não usam rede por padrão, o código instalado é o `main` do repo e a licença é MIT. Ajustes recomendados: `PONYTAIL_MAP=0` se o custo de contexto incomodar; desligar `ledger` (e `sendNames`) na configuração do plugin se não quiser nomes de tarefa em disco; `/ponytail lite` quando uma tarefa pedir amplitude; nunca preencher `webhookUrl` com endereço que você não controla.

## Alternativas

- Copiar o `AGENTS.md` do repo (cerca de 2,7 KB, as mesmas regras segundo o comentário em `getFallbackInstructions`) para o `CLAUDE.md` do projeto: mesmo efeito de texto, sem hooks, mapa, painel nem processos Node.
- Skills e agentes já instalados aqui: `simplify`, `ecc:code-simplifier`, `ecc:search-first`.

## Fontes

- Local, 2026-12-02: `~/.claude/plugins/cache/ponytail/ponytail/5.3.3/` (hooks, skills, `README.md`, `.claude-plugin/plugin.json`), `~/.claude/plugins/marketplaces/ponytail/`, `~/.claude/plugins/installed_plugins.json`, bloco `ponytail@ponytail` das opções em `~/.claude/settings.json` (somente chaves booleanas).
- https://github.com/DietrichGebert/ponytail, commits ebd8654, affbac1, dec89d9; releases v5.3.3, v5.3.2, v5.3.1; `gh api`, 2026-12-02.
- Metadados: `knowledge/repos/_metadados-2026-12-02.md`.
- Reel: `insta-repos/transcricao.md`, item #4.
