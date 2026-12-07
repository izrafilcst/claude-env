# Log de decisões

Formato: data, decisão, motivo, quem decidiu. Mais recente embaixo. Decisões de projeto entram aqui pela skill `project-kickoff`.

| Data | Decisão | Motivo | Quem |
|------|---------|--------|------|
| 2026-12-02 | Obscura: encontrar o repo original e avaliar por estrelas, metadados e leitura de código. Teste e aprovação de uso só no próximo computador | Não há Rust nesta máquina e o owner é novo (conta com menos de 1 ano). Executar código de terceiros sem triagem é o risco que o prompt manda evitar | Usuário |
| 2026-12-02 | Skills novas ficam em `skills/<nome>/`, sem entrar em `environment.json` até aprovação | Entrar no manifesto instala em `~/.claude/skills` de toda máquina | Usuário (aprovou o padrão proposto) |
| 2026-12-02 | Nenhum commit ou push até o usuário revisar | O repo é público e `CLAUDE.md` e `knowledge/` publicariam anotações pessoais | Usuário (aprovou o padrão proposto) |
| 2026-12-02 | Produtos pagos (Pozy, Epidemic Sound, versões pagas de UI): só registrar preço e termos | Sem criar conta nem usar credencial | Usuário (aprovou o padrão proposto) |
| 2026-12-02 | Construir primeiro as 4 skills prioritárias, depois as outras 4 se houver tempo | Controle de escopo e de tempo | Usuário |
| 2026-12-02 | A base de conhecimento fica no `CLAUDE.md` da raiz, não em `config/CLAUDE.md` | `config/CLAUDE.md` é o bloco global instalado em toda máquina | Claude |
| 2026-12-02 | Temas novos entram como 6, 7 e 8, antes de "Princípios transversais". Temas 1 a 5 mantêm o número. `ingest-reel` localiza seções pelo título | A numeração muda a cada inserção | Claude |
| 2026-12-02 | Números das fichas vêm só de `knowledge/repos/_metadados-2026-12-02.md` (script `repo_meta.py`), nunca de texto de subagente | Subagente pode errar ou inventar número | Claude |
| 2026-12-02 | A flag `novo+muitas-estrelas` é sinal fraco neste ecossistema (disparou em 12 de 18 repos) | Quase todo repo de skill é de 2026. Só pesa combinada com `owner<1ano` ou achado no código | Claude |
| 2026-12-02 | O guia D (psicologia de produto) fica como o prompt define, e entra o guia F (agentes que se autocorrigem). Os temas 6 a 8 entram no CLAUDE.md como seções novas | O CLAUDE.md com os 5 temas passou a existir, então a proposta de trocar o guia D deixou de valer | Claude |
| 2026-12-07 | Não lançar mais agentes de pesquisa ou de teste sem pedido do usuário. As 5 fichas de repositório restantes foram feitas direto com o procedimento do `repo-vetter`, e Pozy e a stack por leitura de páginas oficiais | Os agentes que sobravam foram encerrados e a ferramenta mandou tratar o trabalho deles como cancelado | Claude |
| 2026-12-07 | `scan_repo.py` entra no `repo-vetter`: leitura de estrutura e arquivos-chave pela API, com padrões de risco como indício, sempre seguidos de conferência | Padrões geram ruído (por exemplo `eval` e `base64` do `claude-ads` eram alarme falso) e metadados sozinhos não pegaram o repo de engenharia reversa | Claude |
| 2026-12-07 | `marketing-skills.md` renomeada para `marketing-skills-ryze.md` | Dois repositórios com nomes quase iguais (`irinabuht12-oss` e `coreyhaines31`) induziam a erro | Claude |
| 2026-12-07 | As 9 skills ficam em `skills/` e não entram no `environment.json`: cópia manual por projeto, explicada no README | Cada descrição de skill custa contexto em toda sessão (guia B), e o usuário pediu para não carregar o que interfere | Claude |
| 2026-12-07 | O manifesto replica o ambiente atual (`ponytail`, `ui-ux-pro-max`, `impeccable`, as 13 `ig-*`, modelo `sonnet` com assistente `opus`) e deixa de fora memória e estado de uso | Pedido do usuário: replicar e explicar, "sem carregar memórias ou dependências do passado que podem interferir negativamente" | Usuário |
| 2026-12-07 | O bloco do ruflo sai do `CLAUDE.md` global e vai só para o `CLAUDE.md` do projeto, no perfil ruflo. O `doctor` avisa se uma máquina ainda tem o bloco antigo | O bloco falava de memória e de ferramentas que só existem onde o ruflo está ligado, e valia em todo projeto | Claude, por pedido do usuário |
| 2026-12-07 | ECC fica opcional (`--with-ecc`); `impeccable` fica na tag `skill-v4.13.0` | ECC responde por cerca de 73% do texto de descrição de skills e acumula aprendizado com o uso. A tag fixa evita mudança de comportamento sem revisão | Claude |
| 2026-12-07 | Os temas ficam no `CLAUDE.md` mesmo acima de 400 linhas. A skill `ingest-reel` avisa em vez de mover | Decisão do usuário | Usuário |
| 2026-12-07 | Agentes de teste e commit com push autorizados. O push vai para uma branch, não direto para `main` | `main` é o que o instalador de uma linha baixa e o CI roda a instalação de verdade nos 3 sistemas: a branch valida antes | Usuário autorizou, Claude escolheu a branch |
