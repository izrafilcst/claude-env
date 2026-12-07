# mattpocock-skills

Consulta em 2026-12-02. Método: somente leitura via `gh api` e leitura do marketplace local. Nada instalado ou executado.

## Resumo

Coleção de skills de engenharia e produtividade de Matt Pocock (27 listadas no `plugin.json`). Os cinco comandos citados no Reel existem. O fluxo real é mais longo que o do Reel: configurar o repo, entrevistar (grilling), escrever a spec, quebrar em tickets, implementar com TDD e revisão, e fechar com retro.

## Status

[CONFIRMADO] 2026-12-02, https://github.com/mattpocock/skills. Também listado no marketplace oficial local `claude-plugins-official` como plugin `mattpocock-skills`.

## Licença e termos

MIT (metadados). `plugin.json` também declara MIT. Há newsletter da AI Hero (cerca de 60 mil inscritos segundo o README) como funil comercial do autor; as skills em si são gratuitas.

## Estrelas e data

337.649 estrelas (total em 2026-12-02, metadados). Criado em 2026-02-03. O Reel mostrava 31 mil. [SÍNTESE] Provavelmente o ganho do mês, não o total (hipótese).

## Última atividade e release

Último push 2026-11-30 (metadados), commit fe3b143 ("implement: commit before calling code-review"). Release v1.3.2 de 2026-10-29 (metadados). 259 issues abertas (`gh api`, 2026-12-02). O marketplace oficial local fixa o commit 49dd158 (2026-10-09), anterior à tag v1.3.2 (commit d1478fc, 2026-10-29) e ao `main` atual.

## Preço

Não se aplica (código aberto).

## Instalação

Comandos do README (testada: não; não instalado aqui, `installed_plugins.json` não cita mattpocock):

- Claude Code: `claude plugin install mattpocock-skills@claude-plugins-official` ("atualiza sozinho").
- Arquivos editáveis, para qualquer agente: `npx skills@latest add mattpocock/skills -a <agente>`, incluindo `setup-matt-pocock-skills`. Atualizar: `npx skills@latest update`.
- Depois, em cada repo, uma vez: `/setup-matt-pocock-skills` (pergunta qual issue tracker, quais labels de triagem e onde salvar docs).

## O que lê, o que escreve, acessos de rede e permissões

Lidos por inteiro ou quase: README, `plugin.json`, `marketplace.json`, `skills/engineering/grill-with-docs`, `to-spec`, `implement`, `code-review` (início), `retro` e `ask-matt` (início); só o cabeçalho de `implement-spec`; o script `block-dangerous-git.sh`. Não lidas: as outras cerca de 20 skills, `in-progress/` e `misc/` (fora do manifesto do plugin).

- Rede: as skills não têm código de rede. Usam o que o agente já tem (`gh`, GitLab, arquivos locais) conforme o tracker escolhido no setup. Varredura por `curl`, `wget`, `eval`, `sudo` e `rm -rf` em `wizard/template.sh`: sem ocorrências.
- Escrevem: `GLOSSARY.md` e ADRs (grill-with-docs), spec no issue tracker (to-spec, com label `ready-for-agent`), tickets (to-tickets, em `.scratch/` local ou no tracker), commits na branch atual (implement), documentos de handoff.
- Leem: `retro` lê logs de sessão desta máquina (`~/.claude/projects/`), que podem conter segredos colados em conversas.
- Hook opcional: `skills/misc/git-guardrails-claude-code` traz `block-dangerous-git.sh` (bloqueia `git push`, `reset --hard`, `clean -f`, `branch -D`). Está fora do `plugin.json`; só chega por `npx skills`.
- Marketplace próprio: `.claude-plugin/marketplace.json` e `plugin.json` (sem hooks declarados no manifesto lido).
- Contexto: `grill-with-docs`, `to-spec`, `implement`, `retro`, `implement-spec` e `ask-matt` têm `disable-model-invocation: true` (só rodam se você digitar). `code-review` não tem: o modelo pode chamá-la sozinho.

## Riscos

- Colisão de nomes aqui: já existem `code-review` (embutida), `ecc:code-review` e `engineering:code-review`; também `ecc:pr` e `superpowers:test-driven-development` perto de `/pr` e `/tdd`. Em plugin, o nome tende a vir com prefixo (`mattpocock-skills:code-review`), mas isso não foi testado [NÃO VERIFICADO].
- Autoatualização: o plugin do README "atualiza sozinho". Código novo do repo entra sem revisão sua (o marketplace oficial fixa um commit, mitigando).
- Repo em mudança rápida: 259 issues abertas, `CHANGELOG.md` de 67 KB, `in-progress/` com skills ainda instáveis.
- `to-spec` e `to-tickets` escrevem no tracker real (GitHub, GitLab): ações externas e visíveis. Teste com tracker local primeiro.
- `retro` e `handoff` leem ou resumem conversas: cuidado com segredos.
- Requer `jq` no hook de guardrails opcional.

## Faz o que o Reel promete?

Sim. "Fazer o Claude agir como engenheiro de verdade, não chutando": o método é entrevista antes de codar, spec explícita, TDD e revisão em dois eixos. Os cinco comandos existem. A frase "doc, spec, implementa, revisa" confere, com os passos extras acima. O efeito prático sobre a qualidade do código não foi medido: [NÃO VERIFICADO].

### Os cinco comandos do Reel

| Comando | Existe | O que faz de fato |
|---|---|---|
| `/grill-with-docs` | sim | Entrevista implacável sobre o plano. Chama as skills `grilling` e `domain-modeling` e atualiza `GLOSSARY.md` e ADRs ao longo da conversa. |
| `/to-spec` | sim | Não entrevista. Sintetiza a conversa em spec, explora o repo, propõe "seams" de teste (o menor número, o ideal é um) e publica no issue tracker com o label `ready-for-agent`. |
| `/implement` | sim | Implementa a partir de spec ou tickets, chama `/tdd` nos seams combinados, roda typecheck e testes, faz commit na branch atual, chama `/code-review` e comita as correções. |
| `/code-review` | sim | Revisa o diff desde um ponto fixo (commit, branch, tag) em dois eixos, Standards (inclui linha de base de "code smells" de Fowler) e Spec, em subagentes paralelos com contexto limpo. |
| `/retro` | sim | Retrospectiva da sessão voltada ao ambiente do agente: navegação, checagens automáticas, padrões de código, tamanho do `AGENTS.md`, custo de ferramentas, instruções inócuas, acesso a informação. |

### Fluxo real

Pelo `ask-matt` (roteador) e pelo README:

1. `/setup-matt-pocock-skills`, uma vez por repo.
2. `/grill-with-docs` (ou `/grill-me` fora de um repo).
3. Opcional: `/handoff` e `/prototype` quando a dúvida precisa de código descartável.
4. Trabalho de várias sessões: `/to-spec`, depois `/to-tickets` (tickets com dependências), depois `/implement` por ticket (limpando o contexto entre eles) ou `/implement-spec` (subagentes em paralelo numa branch de integração). Trabalho de uma sessão: `/implement` direto.
5. `/tdd` e `/code-review` dentro do `/implement`. `/pr` molda o corpo do pull request.
6. `/retro` fecha o ciclo, rodado na mesma sessão antes de limpar o contexto.

Entradas laterais: `/triage` (issues de terceiros), `/diagnosing-bugs`, `/improve-codebase-architecture`, `/wayfinder` (trabalho grande demais para uma sessão). O Reel acertou a ideia (doc, spec, implementar, revisar) e omitiu setup, tickets e TDD.

## Veredito

**instalar isolado.** Instale no escopo de projeto de um repo de teste, com tracker local no setup, e veja a colisão de nomes antes de promover para o usuário. Justificativa: MIT, autor conhecido, texto das skills lido sem rede nem execução surpresa. Mas o conjunto (27 skills) se sobrepõe ao que já está aqui (`superpowers`, `ecc`, `engineering`), há autoatualização e escrita em tracker externo. O ganho principal é `/grill-with-docs` com `GLOSSARY.md` e ADRs; avalie isso primeiro.

## Alternativas

- `superpowers` (já instalado): `brainstorming`, `writing-plans`, `test-driven-development`, `subagent-driven-development`.
- `ecc:plan`, `ecc:prp-plan`, `ecc:prp-implement`, `ecc:feature-dev`, `ecc:code-review` (já instalados).
- O README do próprio autor cita GSD, BMAD e Spec-Kit como processos que "tomam o controle", em contraste. Não verificados.

## Fontes

- https://github.com/mattpocock/skills: README, `.claude-plugin/plugin.json` e `marketplace.json`, `skills/engineering/{grill-with-docs,to-spec,implement,code-review,retro,ask-matt,implement-spec}/SKILL.md`, `skills/misc/git-guardrails-claude-code/scripts/block-dangerous-git.sh`, commit fe3b143, tag v1.3.2; `gh api`, 2026-12-02.
- Local: `~/.claude/plugins/marketplaces/claude-plugins-official/.claude-plugin/marketplace.json` (entrada `mattpocock-skills`, commit 49dd158), 2026-12-02.
- Metadados: `knowledge/repos/_metadados-2026-12-02.md`.
- Reel: `insta-repos/transcricao.md`, item #2.
