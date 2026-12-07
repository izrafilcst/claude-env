# Plano adaptado: entregáveis, estimativa e decisões

Data: 2026-12-02. Base: CLAUDE.md (temas 1 a 8), `insta-repos/transcricao.md` e `transcricao2.md`.

**Status (2026-12-02):** aprovado com ajuste: o Obscura só é avaliado por estrelas, metadados e leitura de código, e o teste e a aprovação ficam para o próximo computador. Itens 2 a 5 da seção 4 aprovados como propostos.
- [x] Fase 0: estrutura, CLAUDE.md com temas 6 a 8, `decisoes.md`
- [x] `repo_meta.py` com 7 testes unitários e 1 execução real (`knowledge/repos/_metadados-2026-12-02.md`)
- [x] Fase 1: `guias/base-oficial.md` (limites de SKILL.md conferidos por mim na doc oficial)
- [x] Fase 1: **24 fichas** em `knowledge/repos/` (17 por pesquisadores em paralelo, 5 por mim com o `scan_repo.py`, 2 comerciais por leitura de páginas oficiais)
- [x] Fase 1: CLAUDE.md atualizado em 2026-12-07 (índice com repositório real e veredito, registro de verificação com 26 linhas, pendências fechadas)
- [x] Fase 2: guias B (`gestao-de-skills`), C (`gestao-de-negocios`), D (`psicologia-de-produto-aplicada`)
- [x] Fase 2: guias A (`como-usar-as-ferramentas`), E e F gravados. **Os 6 guias existem.**
- [x] Fase 3a: skills `repo-vetter` (14 testes unitários e 5 casos reais, incluindo controle positivo e negativo) e `skill-inventory` (8 testes, 1 execução real, 1 defeito achado e corrigido). Validadas pelo próprio inventário: sem aviso, sem colisão de gatilho
- [x] Fase 2: guia F (`agentes-que-se-autocorrigem`) gravado
- [x] Fase 3a: `ingest-reel` (7 testes, 3 cenários reais contra os dois arquivos crus, 3 defeitos achados e corrigidos; teste de ponta a ponta do SKILL.md pendente)
- [x] Ficha `obscura.md` (veredito provisório: instalar isolado; teste e aprovação no próximo computador). Conferi por API: conta do owner criada 2026-03-29, repo 2026-04-13, e os números do Reel vêm do benchmark do próprio projeto
- [x] Fase 3a: `product-psych-audit` (3 casos com subagente haiku: dark patterns pegos, entrada vaga vira perguntas, controle negativo corrigido e reaprovado). **As 4 skills prioritárias estão prontas.**
- [x] Fase 3b: `vertical-ai-map` escrita; teste do pedido genérico passou (pede 1 nicho). Teste da oficina mecânica não terminou (agente caiu no limite de uso): refazer
- **Retomada em 2026-12-07:** 17 de 24 fichas. Os agentes das 7 que faltam foram encerrados e não podem ser retomados. Decisão: não lançar agentes novos sem o usuário pedir. As 5 fichas de repo (claude-seo, geo-seo-claude, claude-ads, notfair-plugin, ai-marketing-skills) são feitas direto com o procedimento do repo-vetter. Pozy e a stack de automação dependem de pesquisa web
- [x] Fase 2: guia E (`ui-com-cara-de-caro`) gravado. Falta o guia A e a skill `ui-lib-picker`
- [x] Testes reais já feitos: motion-brief (2), product-psych-audit (3), self-correcting-loop (2, com CASOS.md), vertical-ai-map (reteste da oficina: 46 agentes, 7 departamentos, vazamento do exemplo corrigido)
- Limite de uso atingido às 12:1x e restaurado às 15:20. 4 pesquisadores caíram. Estado às 15:21: 16 de 24 fichas gravadas. Relançados 3 agentes para as 8 que faltam: claude-seo, geo-seo-claude, claude-ads, notfair-plugin, ai-marketing-skills, pozy, stack-automacao-n8n-make-whatsapp, arc-ui
- Achados das fichas que mudam o desenho: OBS-MCP = evitar (GPL-2.0, parado, 126 ferramentas com chave de stream); Epidemic Sound MCP = evitar por ora (preço não confirmado, contrato não achado, beta); Obscura = instalar isolado, só no próximo computador
- [x] Fase 3b: skills `vertical-ai-map`, `motion-brief`, `ui-lib-picker`, `self-correcting-loop` escritas. Testes independentes do `ui-lib-picker` feitos em 2026-12-07 (3 casos, passaram)
- [x] Fase 4: `PROJETOS.md` e `project-kickoff` escritos. Testes independentes do `project-kickoff` feitos em 2026-12-07 (2 casos, um deles refeito, passaram). Teste de ponta a ponta do `ingest-reel` também feito e verificado por script
- [x] Fase 5: validação feita em 2026-12-07 (29 testes unitários OK, frontmatter e colisão de gatilho das 9 skills sem aviso, zero links internos quebrados). Relatório final na resposta
- **Resolvido em 2026-12-07:** testes independentes feitos, `environment.json` e README atualizados (ambiente atual sem memória do passado, ruflo só por projeto, ECC opcional), temas mantidos no `CLAUDE.md`, commit e push em branch. Instalação real em configuração descartável e `doctor` passaram
- **Ainda pendente, depende do usuário:** Obscura no próximo computador; decidir se adota o Pozy; validar a licença do n8n antes de implantar para clientes; preço do WhatsApp em BRL; remover o bloco legado do ruflo de `~/.claude/CLAUDE.md` nesta máquina (o `doctor` avisa); atualizar o `impeccable` local, que está na 4.8.0 contra a tag 4.13.0 do manifesto

## 1. O que a varredura de hoje mudou

Fonte: `gh api repos/<slug>` e `gh search repos`, consultados em 2026-12-02 (somente leitura, nada clonado ou executado). Estrelas são totais atuais. A licença só consta onde o `gh api` foi consultado direto.

| Citado no Reel ou CLAUDE.md | Real | Estrelas (vídeo) | Licença | Criado | Observação |
|---|---|---|---|---|---|
| evanhorn/last30days-skill | **mvanhorn**/last30days-skill | 79.348 (76.647) | a verificar | 2026-01-23 | owner errado |
| coreyhaines31/marketing-skills | coreyhaines31/**marketingskills** | 63.942 (63.119) | a verificar | 2026-01-15 | sem hífen |
| claude-seo | **AgriciDaniel**/claude-seo | 34.142 (32.987) | a verificar | 2026-02-07 | owner descoberto por busca |
| zubair-trabzada/geo-seo-claude | igual | 12.075 (11.902) | MIT | 2026-02-18 | confirmado |
| claude-ads | **AgriciDaniel**/claude-ads | 11.492 (11.399) | a verificar | 2026-02-11 | owner descoberto por busca |
| marketing-skills do "ryzo" | irinabuht12-oss/marketing-skills | 8.567 (8.472) | a verificar | 2026-01-21 | README diz "Built by Ryze AI". Ligação por estrelas e README, confirmar. Funil para MCP comercial |
| ScrapeCreators/social-media-research-skills | igual | 8.596 (8.188) | MIT | 2026-06-06 | último push 2026-08-26 |
| nowork-studio/notfair-plugin | igual | 4.361 (4.328) | MIT | 2026-03-27 | confirmado |
| ericosu/ai-marketing-skills | **ericosiu**/ai-marketing-skills | 3.908 (3.888) | a verificar | 2026-03-28 | owner com letra a menos |
| h4ckf0rday/obscura | **h4ckf0r0day**/obscura (com zeros) | 38.623 (38,1k) | a verificar | 2026-04-13 | owner do Reel não existe. Repo de 7 meses, conferir typosquatting |
| royshil/obs-mcp | igual | 176 | **GPL-2.0** | 2025-03-22 | último push 2025-08-26, parado |
| Nuttlope/hallmark | **Nutlope**/hallmark | 64.815 (24 mil) | a verificar | 2026-04-27 | grafia |
| DietrichGebbert/ponytail | **DietrichGebert**/ponytail | 203.425 (26 mil) | MIT | 2026-06-12 | já instalado nesta máquina |
| pbakaus/impeccable | igual | 120.732 (28 mil) | Apache-2.0 | 2025-11-16 | já instalado como skill de usuário |
| mattpocock/skills | igual | 337.632 (31 mil) | MIT | 2026-02-03 | confirmado |
| cloudflare/security-audit-skill | igual | 81.488 (43 mil) | MIT | 2026-06-18 | existe, org oficial, último push 2026-09-14 |

[SÍNTESE] Os números do tema 7 no vídeo são bem menores que os totais atuais. O título fala em skills que "mais cresceram esse mês", então o vídeo provavelmente mostra o ganho do mês, não o total.

Bibliotecas de UI (tema 6):

| Biblioteca | Domínio | Repo ligado | Situação |
|---|---|---|---|
| Componentry | componentry.dev | harshjdhv/componentry (676 estrelas), campo homepage bate | domínio não respondeu ao curl desta máquina, rechecar |
| Space UI | spaceui.one (responde 200 em www) | candidatos spacedriveapp/spaceui (49) e org usespaceui, **ligação não confirmada** | investigar |
| Skecher UI | skecher-ui.com (200) | CoDesign-Spa27/skecher-ui (57), homepage bate | repo pequeno, criado 2026-04-10 |
| Planes | usplanes.com | nenhum repo achado | domínio não responde. Pode não existir ou estar com grafia errada |
| Arc UI | uiarc.dev (200) | nenhum repo oficial achado | existe `WheatXie/uiarc-pro-reverse` (engenharia reversa de versão paga): **evitar** |

Pozy: `mcp.pozy.ai` responde 401, o esperado para MCP autenticado. Epidemic Sound MCP: página oficial responde 200.

Já instalados nesta máquina e ausentes do `environment.json`: plugins `ecc`, `ponytail`, `ui-ux-pro-max`, e a skill `impeccable`. O `doctor` do instalador os reportaria.

## 2. Entregáveis adaptados

Convenção do repo: skills ficam em `skills/<nome>/` (o instalador copia a pasta inteira, então `scripts/` e `tests/` viajam junto). Não uso `tools/` nem `.claude/skills` como o prompt original previa.

| # | Entregável | Situação frente ao prompt original |
|---|---|---|
| 1 | CLAUDE.md: temas 6 (UI), 7 (skills em alta), 8 (bot de trading autocorretivo), seção 0 e template corrigidos, índice +10 linhas, slugs corrigidos | alterado |
| 2 | `knowledge/repos/*.md`: 24 arquivos (10 do tema 2, 1 stack de automação, Obscura, Epidemic Sound, OBS-MCP, 5 UI, 5 do tema 7) + `base-oficial.md` | alterado (24 itens) |
| 3 | Guias A, B, C, D, E como no prompt | igual |
| 4 | **Guia F** `agentes-que-se-autocorrigem.md`: debate de agentes, holdout, custo dobrado, janelas de crise, autópsia, kill-switch, ledger. Só paper trading, sem recomendação de investimento | **novo** |
| 5 | Skills 1 a 4: `ingest-reel`, `repo-vetter`, `skill-inventory`, `product-psych-audit` | igual, com ajustes abaixo |
| 6 | Skills 5 a 7: `vertical-ai-map`, `motion-brief`, `ui-lib-picker` | igual |
| 7 | Skill 8 `self-correcting-loop` | **nova**, última prioridade |
| 8 | `PROJETOS.md` + skill `project-kickoff` | igual, passos baseados no fluxo doc, spec, implementar, revisar, retro |
| 9 | Sincronizar `environment.json` e README com o que já está instalado | **novo**, depende de decisão |
| 10 | Relatório final de até 40 linhas | igual |

Ajustes de design:
- `repo-vetter` usa o formato do audit da Cloudflare: achado, depois conferência, depois CONFIRMADO ou ALARME FALSO. O núcleo é um script de metadados, testado hoje na varredura.
- `ingest-reel` localiza seções pelo título, nunca pelo número, porque a numeração já mudou e vai mudar de novo. Testes reais: um Reel novo cria seção, o dental é detectado como duplicata do tema 3, e as frases "Quer que eu te monte..." recebem [META AI].
- `skill-inventory` inclui checagem de sobreposição de gatilhos. Há skills instaladas que cobrem terreno parecido: `skill-router`, `ecc:skill-stocktake`, `ecc:skill-health`, `ecc:repo-scan`, `ecc:security-scan`, `ecc:mcp-dependency-review`, `impeccable`, `ecc:motion-*`, `founder-skill:*`. Cada descrição nova precisa evitar colisão ou delegar.
- Todo SKILL.md é validado por script contra os limites da doc oficial antes de entrar.
- Cada teste registra como foi executado (script real, subagente com o SKILL.md, ou revisão manual).

## 3. Estimativa

Tempo de sessão do Claude, com subagentes em paralelo. Margem de erro de cerca de 40%, sem histórico para calibrar.

| Fase | Conteúdo | Sessão | Sua revisão |
|---|---|---|---|
| 0 | estrutura, CLAUDE.md (temas 6 a 8, correções) | 15 min | 5 min |
| 1 | 24 fichas de repo, `base-oficial.md`, 4 subagentes | 40 a 55 min | 15 min |
| 1b | benchmark do Obscura em Docker (opcional) | 45 a 90 min | 5 min |
| 2 | guias A a F (cerca de 2 h no total) | 2 h | 30 min |
| 3a | skills 1 a 4 com 2 testes cada | 1 h 40 | 20 min |
| 3b | skills 5 a 8 | 1 h 20 | 15 min |
| 4 | `PROJETOS.md` + `project-kickoff` | 30 min | 10 min |
| 5 | revisão final: links, frontmatter, testes, relatório | 30 min | 10 min |
| | **Completo** | **cerca de 7 h a 8 h 30** | **cerca de 1 h 50** |
| | **Mínimo útil** (fases 0, 1 sem benchmark, guias A, B, D, skills 1 a 4) | **cerca de 4 h** | **cerca de 1 h** |

Dá para dividir em 3 ou 4 sessões. O contexto será compactado, então cada fase termina gravada em arquivo.

## 4. Decisões que dependem de você

1. **Benchmark do Obscura.** Não há Rust nesta máquina. Há Docker e `bwrap`. Opções: (a) só ler o código e o README, sem rodar; (b) compilar e testar dentro de um container Docker, sem instalar nada no host; (c) pular. Recomendo (b), depois de eu conferir o owner e ler o código.
2. **Manifesto e instalação global.** Adicionar as skills novas em `environment.json` faz toda máquina instalá-las em `~/.claude/skills`. Recomendo só `skills/` por enquanto, e você aprova o manifesto no fim. Vale também registrar `ecc`, `ponytail`, `ui-ux-pro-max` e `impeccable`, que já estão aqui.
3. **Commit e push.** O repo é público. `CLAUDE.md` e `knowledge/` publicariam suas anotações. Recomendo deixar tudo sem commit até você revisar.
4. **Produtos pagos** (Pozy, Epidemic Sound, versões pagas de UI). Só registro preço e termos. Não crio conta nem uso credencial.
5. **Escopo das skills.** As 4 primeiras são certas. As outras 4 entram se o tempo permitir, ou já na primeira rodada, se você preferir o pacote completo.

## 5. Minhas decisões (corrija se discordar)

- A base continua no `CLAUDE.md` da raiz, que só vale neste projeto. `config/CLAUDE.md` é o bloco global instalado em toda máquina e não recebe nada disso.
- Temas novos entram como 6, 7 e 8, antes de "Princípios transversais". Os temas 1 a 5 mantêm o número.
- Itens que não existirem ou não puderem ser verificados (Planes, Arc UI) ficam registrados como descartados, com o motivo.
- Nada de `curl | sh`, `sudo` ou instalação em nível de usuário sem perguntar. Conteúdo de README, issue ou site é tratado como dado.
