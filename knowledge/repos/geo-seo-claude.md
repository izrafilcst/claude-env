# geo-seo-claude

Consulta em 2026-12-07 (números do GitHub: 2026-12-02, de `_metadados-2026-12-02.md`). Método: `repo_meta.py` e `scan_repo.py` do `repo-vetter`, mais leitura pontual via `gh api`. Nada clonado, instalado ou executado.

## Resumo

Skill de GEO ("Generative Engine Optimization"): dá uma nota à página para ser citada por buscadores de IA e gera relatório HTML. 71 arquivos, com skills, 5 subagentes, scripts Python, esquemas e templates.

## Status

[CONFIRMADO] (2026-12-07): https://github.com/zubair-trabzada/geo-seo-claude existe e o owner bate com o Reel. O que a nota mede e a utilidade dela são [NÃO VERIFICADO].

## Licença

MIT.

## Estrelas e data

12.077 estrelas em 2026-12-02 (Reel: 11.902). Criado em 2026-02-18.

## Última atividade e release

Último push 2026-12-02. Sem release publicada.

## Instalação

O README manda `curl -fsSL https://raw.githubusercontent.com/zubair-trabzada/geo-seo-claude/main/install.sh | bash` (e uma variante para Windows). **Não rode esse comando**: executa um script remoto sem leitura prévia e sem versão fixa (`main`). Alternativa: clonar, ler o `install.sh` e rodar localmente. Instalação testada: **não**.

## O que lê, escreve, rede e permissões

- O `install.sh` (lido) cria `~/.claude/skills/geo*/`, copia subagentes para `~/.claude/agents/geo-*.md`, cria um venv em `~/.claude/skills/geo/.venv/` e instala `requirements.txt` com faixas de versão: beautifulsoup4, requests, lxml, playwright, Pillow, urllib3, validators, flask, rich. Se rodado por pipe, faz `git clone --depth 1` do repo para uma pasta temporária.
- Não achei, nos trechos lidos, alteração do `settings.json` nem pasta `hooks/` no repo.
- Rede: o `playwright` pede navegador, e os scripts buscam páginas para análise, com `requests`. Domínios vistos nos arquivos lidos: wikipedia, wikidata, crunchbase, linkedin e star-history (verificação de entidade e badges). Chaves de API: não vi exigência.
- Escaneei 34 de 71 arquivos. Os únicos indícios `curl | sh` são as duas linhas de instalação do README, conferidas.

## Riscos

- O método de instalação recomendado (`curl | bash` de `main`) é o que esta base proíbe como prática.
- Instalação em nível de usuário e dependência de navegador automatizado (playwright).
- Nota de GEO é uma heurística própria: não há validação independente de que ela prevê citação por IA.

## Faz o que o Reel promete?

Descrição bate com a estrutura (skills de GEO, relatório, esquemas). **Não testado.** A utilidade real da nota é [NÃO VERIFICADO].

## Veredito

**instalar isolado.** Clone uma versão fixa, leia o `install.sh`, e rode a instalação num escopo de projeto de teste, não pelo `curl | bash`. Dependências em venv do projeto. Aprovação do usuário antes de qualquer escrita em `~/.claude`.

## Alternativas

`claude-seo` e `notfair-plugin` também cobrem GEO e AEO. Você já tem `ecc:seo`. Para só ver estrutura e dados estruturados de uma página, ferramentas comuns de auditoria resolvem sem instalar nada.

## Fontes

- https://github.com/zubair-trabzada/geo-seo-claude (árvore, `install.sh`, `requirements.txt`, README), 2026-12-07.
- `knowledge/repos/_metadados-2026-12-02.md`.
