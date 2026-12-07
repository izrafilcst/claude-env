# ingest-reel

Transforma texto bruto de Reels (resumidos pela Meta AI) em seções do CLAUDE.md da base de conhecimento, sem repetir temas já registrados.

- O script só lê e imprime JSON. Quem edita o CLAUDE.md é o agente, seguindo o `SKILL.md`.
- Analisar: `python3 skills/ingest-reel/scripts/ingest.py analyze RAW.txt --claude-md CLAUDE.md`
- Renumerar: `python3 skills/ingest-reel/scripts/ingest.py renumber CLAUDE.md`
- Testar: `python3 -I -m unittest discover -s skills/ingest-reel/tests`
- Casos de teste e resultados reais: `tests/CASOS.md`
- Instalar: copiar a pasta para `.claude/skills/` do projeto. Instalação global só com aprovação do usuário.
- Não verifica repositórios: isso é do `repo-vetter`.
