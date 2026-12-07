# Base oficial: Claude Code (skills, memória, MCP, hooks, subagentes, plugins)

Consulta: 2026-12-02. Fonte: documentação oficial da Anthropic (code.claude.com e platform.claude.com). Citações no original em inglês.
Método: subagente leu as páginas. Os itens marcados **(conferido)** eu reli diretamente na página oficial. Os demais seguem o relato do subagente, sem releitura minha. "Não encontrei" significa que a página lida não traz a informação.

## 1. Estrutura de uma skill

URLs: https://code.claude.com/docs/en/skills.md e https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

- Arquivo `SKILL.md` dentro de uma pasta com o nome da skill. A linha `---` de abertura precisa ser a primeira do arquivo.
- "All fields are optional. Only `description` is recommended." Campos: `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `hooks`, `paths`, `shell`, `metadata`, `license`, `compatibility`. Campo desconhecido é ignorado sem erro.
- `name` (plataforma) **(conferido)**: máximo 64 caracteres, só letras minúsculas, números e hífens, sem tags XML, sem as palavras reservadas `anthropic` e `claude`. Padrão: nome da pasta. Não achei regra que obrigue igualdade com a pasta.
- `description` (plataforma) **(conferido)**: não vazia, máximo 1.024 caracteres, sem tags XML. No Claude Code, `description` mais `when_to_use` são cortadas em 1.536 caracteres na listagem: coloque o caso de uso principal primeiro.
- Corpo do `SKILL.md` **(conferido)**: menos de 500 linhas. Material extra vai para arquivos separados, a um nível de profundidade, com sumário se passar de 100 linhas.
- Divulgação progressiva: só a descrição fica no contexto. O corpo carrega quando a skill é usada, e os arquivos de apoio quando o Claude precisa deles.
- Scripts: a pasta `scripts/` é executada, não carregada no contexto.
- Locais e precedência: pessoal `~/.claude/skills/<nome>/SKILL.md`, projeto `.claude/skills/<nome>/SKILL.md`, plugin `<plugin>/skills/<nome>/SKILL.md`, empresa em managed settings. "Enterprise over personal, and personal over project." Skills de plugin viram `/plugin:skill`, sem colisão.

## 2. Skill adicionada com a sessão aberta

URL: https://code.claude.com/docs/en/skills.md

- O Claude Code observa as pastas de skills e detecta adições, edições e remoções na sessão atual. Se não aparecer, rode `/reload-skills`.
- Exceção: uma `.claude/skills/` em subpasta abaixo de onde a sessão começou só carrega na primeira vez que o Claude lê ou edita um arquivo daquela subpasta.
- Consequência para este repo: `skills/` na raiz do repo **não** é caminho de descoberta. Para testar ao vivo, copiar para `.claude/skills/`.

## 3. A analogia de onboarding

URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices **(conferido)**

Trecho exato: "`SKILL.md` serves as an overview that points Claude to detailed materials as needed, like a table of contents in an onboarding guide."
A doc compara o `SKILL.md` a um **sumário** de guia de onboarding. A frase "guia de onboarding para um novo membro do time" do Reel não aparece nessa página. Pendência 6 do CLAUDE.md: corrigir a atribuição.

## 4. `claude mcp add`

URL: https://code.claude.com/docs/en/mcp.md

- stdio: `claude mcp add [options] <nome> -- <comando> [args...]` (o `--` separa as opções do Claude das do servidor). Exemplo da doc: `claude mcp add --env AIRTABLE_API_KEY=CHAVE --transport stdio airtable -- npx -y airtable-mcp-server`.
- HTTP: `claude mcp add --transport http <nome> <url>`. SSE existe, mas "is deprecated. Use HTTP servers instead".
- Escopos: `local` (padrão, privado, em `~/.claude.json` sob o caminho do projeto), `project` (arquivo `.mcp.json` na raiz do projeto) e `user` (em `~/.claude.json`, todos os projetos).
- `.mcp.json`: `{"mcpServers": {"nome": {"type": "http", "url": "..."}}}`. Variáveis `${VAR}` e `${VAR:-padrão}`.
- Gestão: `claude mcp list`, `claude mcp get <nome>`, `claude mcp remove <nome>`.
- `claude mcp add obscura` sem comando nem URL: **não encontrei na doc**. Todos os exemplos trazem comando ou URL. O comando do Reel não é confirmável como está.

## 5. CLAUDE.md e memória

URL: https://code.claude.com/docs/en/memory.md

- Carregamento: arquivos da hierarquia acima do diretório de trabalho entram na abertura. Os de subpastas entram sob demanda, quando o Claude lê ou edita algo ali.
- Imports: `@caminho/arquivo`, relativo ao arquivo que importa, recursivo até 4 níveis. Imports dentro de blocos de código são ignorados.
- Tamanho: "target under 200 lines per CLAUDE.md file". Imports **não** reduzem o custo de contexto, porque o arquivo importado carrega junto.
- Instruções contraditórias: "Claude may pick one arbitrarily".
- Memória automática em `~/.claude/projects/<projeto>/memory/`. Só as primeiras 200 linhas ou 25 KB do `MEMORY.md` carregam.

## 6. Hooks

URLs: https://code.claude.com/docs/en/hooks.md e https://code.claude.com/docs/en/hooks-guide.md

- Eventos incluem SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, SubagentStart, SubagentStop, PreCompact, SessionEnd e vários outros (lista completa na página).
- Formato no settings.json: evento, grupo com `matcher`, lista `hooks`. Cada handler tem `type` (`command`, `http`, `mcp_tool`, `prompt` ou `agent`), `command`, `timeout` (padrão 600 s em `command`).
- Locais: `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, política gerenciada, `hooks/hooks.json` de plugin, frontmatter de skill e de subagente.
- Bloquear: "Exit with code 2 to block the action", com a mensagem no stderr. Para impor política, use `exit 2`.
- Injetar contexto: `hookSpecificOutput.additionalContext` vira um "system reminder". Acima de 10.000 caracteres vira arquivo, com prévia de 2.000.
- Risco: o filtro `if` é best-effort. Permissão rígida deve usar o sistema de permissões, não um hook. A seção "Security considerations" não foi lida por truncamento: não afirmo seu conteúdo.

## 7. Subagentes

URL: https://code.claude.com/docs/en/sub-agents.md

- Arquivo Markdown com frontmatter YAML em `.claude/agents/<nome>.md`. O corpo vira o prompt de sistema.
- Obrigatórios: `name` (até 256 caracteres, sem `:`) e `description`. Outros: `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation`, `color`.
- Prioridade: managed, flag `--agents`, `.claude/agents/`, `~/.claude/agents/`, plugin.
- Em plugins, `hooks`, `mcpServers` e `permissionMode` são ignorados "for security reasons".

## 8. Plugins e marketplaces

URLs: https://code.claude.com/docs/en/plugins/create.md, .../manifest-reference.md, .../marketplace-reference.md, .../install.md

- Manifesto `.claude-plugin/plugin.json`: só `name` é obrigatório, em kebab-case. Componentes na raiz do plugin: `skills/`, `agents/`, `hooks/hooks.json`, `.mcp.json`. `commands/` é a forma antiga: "Use `skills/` for new plugins".
- Marketplace `.claude-plugin/marketplace.json`: `name`, `owner` e `plugins`. Cada plugin exige `name` e `source` (`./caminho`, `github`, `url`, `git-subdir`, `npm`, `archive`, `command`).
- Comandos: `claude plugin install <plugin>@<marketplace> [--scope project|local]`, `enable`, `disable`, `uninstall`, `update`, `list`, `validate <caminho>`, `init <nome>`, `marketplace add|list|update|remove`. Teste sem marketplace: `claude --plugin-dir ./meu-plugin`. Os comandos vêm de install.md e create.md, não da página de CLI.
- Escopos: user, project (commitado) e local. "The local setting overrides the project setting, and the project setting overrides the user setting."

## 9. Slash commands próprios

URLs: https://code.claude.com/docs/en/commands.md e skills.md

- "To add your own commands, see skills": o caminho atual é criar skill, e o `name` define o `/nome`. `commands/` é a forma antiga.
- Não encontrei na doc lida o uso de `$ARGUMENTS` nem qual prevalece quando uma skill repete o nome de um comando existente.

## 10. Boas práticas oficiais para skills

URL: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

- Descrição como gatilho: "should include both what the Skill does and when to use it". Escrever em terceira pessoa. Caso de uso principal primeiro.
- Concisão: "Only add context Claude doesn't already have."
- Scripts para operações determinísticas ("Prefer scripts for deterministic operations"), e deixar clara a intenção: "Run `x.py`" (executar) ou "See `x.py`" (ler).
- Avaliação antes da documentação: "Create evaluations BEFORE writing extensive documentation." Checklist da doc: pelo menos 3 avaliações e teste com Haiku, Sonnet e Opus.
- Teste em sessão limpa: "leftover context from authoring the skill will mask gaps in the written instructions".
- Existe `claude plugin eval` para avaliar plugins. Não li a página, então não descrevo o formato.
- Não encontrei regra explícita de "uma skill, um propósito": a doc recomenda organização por domínio.

## Limites para validar SKILL.md (usados pelo script de validação)

| Campo | Limite | Fonte |
|-------|--------|-------|
| `name` | até 64 caracteres, `[a-z0-9-]`, sem `anthropic` nem `claude`, sem tags XML | platform **(conferido)** |
| `description` | 1 a 1.024 caracteres, sem tags XML | platform **(conferido)** |
| `description` + `when_to_use` na listagem | cortado em 1.536 caracteres | skills.md |
| corpo do SKILL.md | menos de 500 linhas | platform **(conferido)** |
| frontmatter | `---` na primeira linha | skills.md |
| CLAUDE.md | alvo abaixo de 200 linhas por arquivo | memory.md |

## O que isto muda neste projeto

1. Nenhuma skill nova pode ter "claude" ou "anthropic" no nome.
2. O `CLAUDE.md` da raiz tem 368 linhas, quase o dobro do alvo oficial de 200, e todas carregam em toda sessão neste repo. Opção: deixar nele só índice e regras, e mover os temas para `knowledge/` (arquivos lidos sob demanda). Decisão do usuário, registrada como pendência.
3. Teste ao vivo de skill exige cópia em `.claude/skills/`, porque `skills/` na raiz não é caminho de descoberta.
