# repo-vetter

Avalia um repositório do GitHub antes de instalar: metadados, identidade, leitura segura do código e relatório de 1 página com veredito.

- Só lê, via `gh api`. Não clona nem executa nada do repositório avaliado.
- Metadados: `python3 skills/repo-vetter/scripts/repo_meta.py owner/repo` (ou `"?termo"` para buscar).
- Leitura segura e padrões de risco, sem clonar: `python3 skills/repo-vetter/scripts/scan_repo.py owner/repo`.
- Testar: `python3 -I -m unittest discover -s skills/repo-vetter/tests`
- Casos de teste e resultados reais: `tests/CASOS.md`
- Instalar: copiar a pasta para `.claude/skills/` do projeto. Instalação global só com aprovação do usuário.
- Complementa `ecc:mcp-dependency-review` (config MCP) e `ecc:security-scan` (config do usuário).
