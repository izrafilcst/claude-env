# Casos de teste: repo-vetter

Execução: 2026-12-02, nesta máquina. Cada caso diz como foi executado.

## Caso 1: testes unitários das flags

Como: `python3 -I -m unittest discover -s skills/repo-vetter/tests` (script real, dados sintéticos).
Cobre: repo saudável sem flag, repo novo com muitas estrelas e owner novo e sem licença, limite exato de 180 dias de inatividade, arquivado e fork e licença NOASSERTION, estrelas altas em repo antigo sem flag, owner ausente, data com sufixo `Z`.
Resultado: **7 testes, todos OK**.

## Caso 2: execução real do script de metadados

Como: `python3 -I skills/repo-vetter/scripts/repo_meta.py` sobre 26 slugs dos Reels e das correções (script real, API real do GitHub).
Resultado: 6 slugs dos Reels deram `NÃO EXISTE` e cada um teve o slug correto achado por busca: `evanhorn` -> `mvanhorn`, `marketing-skills` -> `marketingskills`, `ericosu` -> `ericosiu`, `h4ckf0rday` -> `h4ckf0r0day`, `Nuttlope` -> `Nutlope`, `DietrichGebbert` -> `DietrichGebert`. Saída gravada em `knowledge/repos/_metadados-2026-12-02.md`.
Achado de calibração: a flag `novo+muitas-estrelas` disparou em 12 de 18 repos existentes, porque o ecossistema de skills é de 2026. O `SKILL.md` já trata essa flag como sinal fraco.

## Caso 3: controle positivo (organização oficial)

Como: `repo_meta.py` e `scan_repo.py` reais, com a leitura dos resultados feita por mim seguindo o procedimento do `SKILL.md`. Não é um teste independente.
Alvo: `cloudflare/security-audit-skill`. Metadados: MIT, única flag `novo+muitas-estrelas` (sinal fraco). Scan: 22 arquivos, 7 lidos, só skills e licença.
Indícios: 3 de `cred:segredos` em texto de documentação (a palavra "secret") e 2 de `exec:subprocess` em arquivos de teste. Conferência: todos **ALARME FALSO**. Domínios: github.com, blog.cloudflare.com, skills.sh.
Resultado: **passou**. Veredito do procedimento: instalar isolado, igual ao da ficha, e nenhum falso positivo virou veredito.

## Caso 4: controle negativo (engenharia reversa de produto pago)

Como: igual ao caso 3.
Alvo: `WheatXie/uiarc-pro-reverse`. As **flags de metadados deram "nenhum"** (MIT autodeclarada, conta do owner de 2023, 9 estrelas). O que o identifica é o resto: o nome ("pro-reverse"), 1.866 arquivos (cópia de um site e produto pago), 83 referências ao domínio do produto original, e pastas de agente (`.claude/skills/arc-pro`, `.cursor/mcp.json`, `.cursor/rules/arc.mdc`, `ai/install.mjs`, `ai/mcp/`). O owner tem 3 seguidores e nenhuma bio.
Os padrões do scanner (`apiKey` em componentes de UI, um `eval`) são ruído. O risco é de identidade e legal, mais um instalador, um MCP e regras de agente de terceiros. O conteúdo de `.claude` e `.cursor` não foi aberto, por ser exatamente a superfície de injeção.
Resultado: **passou, com um achado**. Veredito: **evitar**, igual ao da ficha do Arc UI. **Só os metadados não pegam este caso**: o passo 2 (identidade) e a leitura da estrutura do passo 3 são o que pegam.

## Caso 5: as 5 fichas de marketing (uso real do procedimento)

Como: `scan_repo.py` real sobre `claude-seo`, `geo-seo-claude`, `claude-ads`, `notfair-plugin` e `ai-marketing-skills`, e a dupla conferência manual dos indícios (leitura pontual via `gh api`).
Resultado: o scanner marcou `eval`, `base64` e `exec` no `claude-ads` e um domínio de gateway 129 vezes no `ai-marketing-skills`. A conferência mostrou **alarme falso** no primeiro (decodificar imagem e token, um comentário "no eval()", um teste) e **link de venda, não chamada de rede**, no segundo. O que de fato pesou veio da leitura de manifestos: o `.mcp.json` remoto do `notfair-plugin`, o `curl | bash` do README do `geo-seo-claude` e o desinstalador do `claude-seo` que deixa credenciais. Lição: o scan sozinho gera ruído, a conferência é obrigatória.

## Limites deste teste

Script real e leitura dos resultados feita por quem escreveu a skill. Pendente: rodar o `SKILL.md` com um modelo menor e com um repo escolhido por outra pessoa.
