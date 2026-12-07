# Guia A: como usar as ferramentas verificadas

Base: as fichas em `knowledge/repos/` (consultas de 2026-12-02 e 2026-12-07) e `base-oficial.md`. **Nenhuma ferramenta de terceiros foi instalada ou executada nesta consulta**: a instalação testada é **não**, exceto Ponytail e Impeccable, que já estavam instalados. Os prompts são pontos de partida, não receitas testadas. Custo só aparece onde a ficha confirma.

## Instalação segura (vale para todas)

1. Passe a URL pelo `repo-vetter` (ou leia a ficha) antes de qualquer coisa.
2. Instale primeiro em **escopo de projeto de teste** (`.claude/skills/` do projeto), não em `~/.claude`. Para skill, copie a pasta de uma tag ou commit fixo.
3. Nada de `curl | bash`, `sudo` ou `npx` de terceiros sem ler o que roda. Hook de `SessionStart` injeta texto em toda sessão: leia.
4. Teste com dados fictícios. Só depois decida.
5. Skill nova em `.claude/skills/` é detectada na sessão aberta; se não aparecer, `/reload-skills` (doc oficial).

Sintaxes documentadas na doc oficial: `claude plugin install <plugin>@<marketplace> --scope project`; MCP remoto `claude mcp add --transport http <nome> <url>`; MCP local `claude mcp add <nome> -- <comando> [args]`. O `claude mcp add obscura` do Reel, sem comando nem URL, não está documentado.

## Marketing e pesquisa (tema 2)

| Ferramenta | Serve para | Usar quando / não usar | Prompt de partida | Custo |
|------------|-----------|------------------------|-------------------|-------|
| last30days | Resumo de 30 dias de Reddit, X e YouTube sobre um tema | Pesquisa de tendência. Não use como dado auditável | "Use last30days: o que mudou em <tema> nos últimos 30 dias, com as fontes" | MIT. APIs de terceiros: ver ficha |
| marketingskills (coreyhaines31) | Coleção de skills de copy, preço, e-mail frio, teste A/B, lançamento | Escolha só as skills de que precisa (seletivo) | "Com a skill de copy, reescreva esta landing para <público>" | MIT |
| claude-seo | Auditoria de SEO técnico, conteúdo, dados estruturados | Sem extensões, em projeto de teste. Não use o instalador de nível de usuário | "Audite o SEO de <URL> e liste 5 correções por impacto" | MIT. Extensões usam APIs pagas |
| geo-seo-claude | Nota de GEO: ser citado por IA | Clonar e ler o `install.sh`. **Nunca** o `curl \| bash` | "Dê a nota GEO de <URL> e o que mudar" | MIT |
| claude-ads | Auditoria de anúncios pagos | Com dados fictícios. Não conecte conta real antes de testar | "Audite esta campanha exportada (CSV sem dados reais)" | MIT |
| social-media-research-skills | Achar posts que fugiram da média de views | Só se for pagar a API ScrapeCreators | "Ache outliers do nicho <X> nos últimos 30 dias" | MIT, mais a API paga |
| notfair-plugin | Skills de SEO, GEO e mídia paga | Só as skills, **sem o MCP** hospedado e sem OAuth | "Por que o tráfego orgânico de <site> caiu? Use só os dados que eu colar" | MIT. O serviço hospedado: termos não lidos |
| ai-marketing-skills | SEO, outbound e conteúdo (Eric Siu) | Cópia manual de 1 skill. Sem `npx skills add` e sem o Gateway | "Monte o perfil de cliente ideal para <nicho> (modo de teste, sem enviar)" | MIT |
| Pozy | Publicar, responder e medir em redes sociais por MCP | Conta secundária, escopo `read`. Escrita só com aprovação por ação | "Liste os últimos 10 comentários do Instagram de teste e rascunhe respostas, sem enviar" | US$ 29 a 99 por mês, teste de 7 dias com cartão |

## Mídia, browser e motion (temas 4 e 5)

| Ferramenta | Serve para | Usar quando / não usar | Prompt de partida | Custo |
|------------|-----------|------------------------|-------------------|-------|
| Obscura | Browser headless leve para agente | **Só no próximo computador**, em ambiente isolado, depois do teste. Não é substituto do Chrome para site pesado, com anti-bot ou login | (depois do teste) "Busque <URL> e extraia o texto principal" | Apache-2.0 |
| Epidemic Sound MCP | Biblioteca de SFX e música por MCP | Só se você já assina um plano que cobre o uso. Senão, Freesound CC0 | "Liste 3 sons de whoosh suave de até 1 s e a licença de cada um" | Pago, preço oficial não confirmado |
| OBS-MCP | Controlar o OBS por MCP | **Evitar** (GPL-2.0, parado, 126 ferramentas). Grave com OBS manual ou Playwright | (use `motion-brief`) | Grátis, não recomendado |

## UI (tema 6) e skills em alta (tema 7)

| Ferramenta | Serve para | Usar quando / não usar | Prompt de partida | Custo |
|------------|-----------|------------------------|-------------------|-------|
| Componentry | Hero, portfólio, efeitos de vitrine | Um efeito por página. Não use em dashboard, auth e settings | "Monte a hero com 1 componente do Componentry, com `prefers-reduced-motion`" | MIT |
| Space UI (grátis) | App de IA, telas de interação | Camada grátis, em projeto de teste | "Faça o chat com 1 componente do Space UI, sem shader" | Grátis MIT, Pro pago com licença própria |
| Skecher UI | Microinterações | Só estudo e protótipo: **sem licença** | (só para estudar) | Sem licença |
| Planes | Componentes via MCP | **Evitar** por enquanto. Domínio real `useplanes.com` | (use `ui-lib-picker`) | Pro pago |
| Arc UI (grátis) | Dashboard, settings, auth | Parte grátis MIT. Revise o diff do `shadcn add` | "Monte a tela de settings com os componentes grátis do Arc UI" | Grátis MIT, Pro pago (preço inconsistente no site) |
| Hallmark | Evitar "design com cara de IA" | Em projeto de teste, sem hook e sem chave de terceiros | "Revise esta tela com o Hallmark e liste o que parece genérico" | MIT |
| Ponytail | Código mínimo | **Já instalado**: manter | "Resolva isto com o menor código que funciona" | MIT |
| Impeccable | Revisão de design antes de publicar | **Já instalado**: manter | "Faça uma crítica de design desta tela" | Apache-2.0 |
| mattpocock/skills | Fluxo entrevistar, spec, implementar, revisar | Projeto de teste, com tracker local. Há sobreposição com `superpowers` e `ecc` | "Me entreviste sobre este plano antes de codar" | MIT |
| cloudflare/security-audit-skill | Varredura de segurança com dupla conferência | Só em repositório seu, com orçamento e perfil `quick` | "Audite este repo e marque cada achado como CONFIRMADO ou ALARME FALSO" | MIT |

## Stack de automação (tema 3)

| Ferramenta | Usar quando / não usar | Custo |
|------------|------------------------|-------|
| n8n | Para os seus próprios fluxos. **Não** para implantar para clientes, cobrando, até validar a licença (Sustainable Use License) | Licença própria, preço não verificado |
| Make | Plano gratuito (1.000 créditos por mês) para prototipar | Preço de produção não capturado |
| WhatsApp Business Platform | Número de teste, só contatos com opt-in | Por mensagem, valor em BRL não confirmado |

## Evitar (resumo)

`irinabuht12-oss/marketing-skills` (Content Repurposer): sem licença e se auto-registra como plugin. OBS-MCP. Epidemic Sound MCP sem plano. Planes em produção. `uiarc-pro-reverse` nunca.

## Erros comuns

Instalar pelo nome do Reel (na primeira varredura de 16 repositórios, 6 tinham owner ou nome errado e 3 vinham sem owner), rodar o `curl | bash` do README, conectar conta de anúncio ou rede social real no primeiro teste, e confundir o ganho do mês de estrelas com o total.
