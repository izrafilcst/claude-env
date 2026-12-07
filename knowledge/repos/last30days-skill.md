# mvanhorn/last30days-skill

Ficha de verificação, consulta em 2026-12-02. Somente leitura: nada clonado, instalado ou executado. Leitura feita por `gh api repos/.../contents` (ver Fontes).

## Resumo

Skill e plugin de pesquisa que busca um tema nos últimos 30 dias em Reddit, X, YouTube, TikTok, Instagram, Hacker News, Polymarket, GitHub e outras fontes, pontua por engajamento e pede ao modelo uma síntese. O Reel citou o owner errado ("evanhorn"); o dono real é `mvanhorn`. Poderoso, mas é o item de maior superfície de acesso do lote: lê credenciais, pode ler cookies do navegador (com consentimento) e roda um hook em toda sessão.

## Status

[CONFIRMADO] em 2026-12-02: https://github.com/mvanhorn/last30days-skill (slug `evanhorn/last30days-skill` não existe, conforme `_metadados-2026-12-02.md`).
Owner: conta `mvanhorn` criada em 2010-10-26, nome "Matt Van Horn" (https://api.github.com/users/mvanhorn, 2026-12-02). Identidade real da pessoa [NÃO VERIFICADO] fora do GitHub.

## Licença

MIT (`_metadados-2026-12-02.md`).

## Estrelas e data

79.355 estrelas em 2026-12-02 (`_metadados-2026-12-02.md`). Flag da triagem: `novo+muitas-estrelas` (criado em 2026-01-23). A nota de calibração do arquivo de metadados diz que essa flag dispara em quase todo repo do ecossistema; sozinha é sinal fraco.

## Última atividade e release

Último push 2026-12-02. Release v4.8.1 (2026-11-28). Fonte: `_metadados-2026-12-02.md`.

## Instalação

Comando do README (https://github.com/mvanhorn/last30days-skill/blob/main/README.md, lido em 2026-12-02):

```
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

Alternativa citada no README: `npx skills add mvanhorn/last30days-skill -g` (instala via pacote npm de terceiros; não recomendada aqui). Testada: não.
Efeito colateral da instalação como plugin: registra um hook `Stop` (ver abaixo). A primeira execução abre um assistente de configuração que pede consentimentos (cookies, sessão Reddit, conta ScrapeCreators).

## O que lê, o que escreve, acessos de rede e permissões

Permissões declaradas no frontmatter do `SKILL.md`: `allowed-tools: Bash, Read, Write, AskUserQuestion, WebSearch`; binários `node` e `python3` (o runtime pede Python 3.12 ou superior).

Lê:
- `~/.config/last30days/.env`; `.claude/last30days.env` do projeto só se `LAST30DAYS_TRUST_PROJECT_CONFIG` estiver ligado; Keychain do macOS e `pass`.
- Banco de cookies do navegador, somente após consentimento no setup. Segundo o `SECURITY.md`, filtra domínio e nome antes de decifrar: `auth_token` e `ct0` de `.x.com`, `_session_id` de `.truthsocial.com`. Conferi que `cookie_extract.py` recebe `domain` e `cookie_names` por parâmetro; não li o fluxo completo. Para Reddit, a sessão usa o cookie `reddit_session` (docstring de `reddit_session.py`).
- Hook `Stop`: lê a última resposta do assistente ou até 256 KB do fim do transcript da sessão, em todo turno de toda sessão. Só grava se encontrar `All agents reported back!` e `last30days` (`capture_brief_hook.py`). Desligar: `LAST30DAYS_AUTO_CAPTURE=0`.
- Arquivos locais indicados com `--corpus` ou `LAST30DAYS_CORPUS_DIRS`.

Escreve:
- `~/Documents/Last30Days` (relatórios, a cada execução), `~/.config/last30days/` (`.env`, `last-report.json`, `last-run.json`, `corpus-cache.json`), `~/.local/share/last30days/` (`research.db`, `library.db`, `briefs/`).
- Cópia temporária do banco de cookies (modo 0600, apagada depois). Cookies ficam só em memória e vão ao cliente X por variável de ambiente.
- Setup instala `yt-dlp` com Homebrew (macOS) e roda `npx -y @mvanhorn/printing-press-library@0.1.27` para instalar CLIs de terceiros em `~/.local/bin` (`setup_wizard.py`, `SECURITY.md`). Não há comando de limpeza dos dados locais (diz o próprio `SECURITY.md`).

Rede (conforme `SECURITY.md`, afirmação do projeto; sem telemetria declarada):
- Padrão ligado: Reddit, Hacker News, Polymarket, GitHub. Demais fontes ligam com chave, CLI ou opt-in.
- O tema vai a todas as fontes que rodam e ao backend de busca (DuckDuckGo e depois Startpage sem chave paga).
- Tema com cara de empresa ou pessoa vai ao Wikidata; empresa listada vai ao Yahoo Finance; empresa vai também ao USPTO e às páginas de vagas da própria empresa. A faixa de vagas ignora `robots.txt` por padrão (decisão declarada do dono; `LAST30DAYS_JOBS_RESPECT_ROBOTS=1` reverte).
- Se houver chave Gemini, OpenAI, xAI ou OpenRouter no ambiente, o tema e trechos dos resultados vão a esse provedor a cada execução, mesmo que a chave tenha sido definida para outro fim.
- `--publish-html` envia o relatório a `api.ht-ml.app`, só se o flag for passado.

### Como obtém Reddit, X e YouTube (pedido específico)

| Fonte | Como obtém | Credencial | Implicação |
|---|---|---|---|
| Reddit | Padrão sem chave: fragmentos de busca e listagens públicas de reddit.com, JSON de thread, Arctic Shift, busca web `site:reddit.com`, ritmo de 1 req/s (`reddit_keyless.py`, CONFIGURATION.md). Opcional: sessão logada com o seu cookie `reddit_session`. Opcional: ScrapeCreators (pago) para complementar quando o caminho grátis acha menos de 5 threads | nenhuma, cookie com consentimento, ou chave ScrapeCreators | É raspagem de site, não a API oficial. O próprio CONFIGURATION.md avisa que uso automatizado de conta logada pode violar os termos do Reddit. Termos vigentes do Reddit: [NÃO VERIFICADO] |
| X | Uma de cinco rotas: `X_BEARER_TOKEN` (API oficial v2, créditos do seu projeto de desenvolvedor, só cobre cerca de 1 semana sem acesso a arquivo completo); `XAI_API_KEY` (paga); `XQUIK_API_KEY` (serviço de terceiros por chave); CLI `grok` logada; ou "grátis" com cookies `AUTH_TOKEN` e `CT0` do navegador, usados pelo cliente Bird vendorizado (subconjunto de @steipete/bird) que fala com o GraphQL interno do X | chave paga ou cookies de sessão | A rota grátis usa sua sessão logada num cliente não oficial: risco para a conta e para os termos do X (termos vigentes [NÃO VERIFICADO]). No Linux o scan nativo de cookies só lê Firefox |
| YouTube | `yt-dlp` instalado (busca, transcrições e comentários sem chave). ScrapeCreators (pago, créditos) complementa busca quando yt-dlp acha menos de 3 vídeos e resgata transcrições | nenhuma para o caminho base; chave ScrapeCreators para o extra | yt-dlp raspa o YouTube e pode quebrar ou ser bloqueado. Setup oferece criar conta ScrapeCreators por login device-code do GitHub (não lê o token do `gh`); a doc cita 10.000 chamadas grátis (CONFIGURATION.md), valor que não conferi na fonte do fornecedor [NÃO VERIFICADO] |

Sem cookies nem chaves pagas, o que funciona de imediato: Reddit público, Hacker News, Polymarket, GitHub, patentes e vagas (README). X fica sem cobertura ou depende de uma das rotas acima.

## Riscos

Cada item segue: achado, conferência, resultado.

1. Hook `Stop` global. Conferi `.claude-plugin/hooks.json` e `capture_brief_hook.py`: roda `python3` após cada turno, lê parte do transcript, escreve só com o marcador. Resultado: CONFIRMADO, é comportamento ambiente, o changelog informa que o README passou a divulgar o hook e como desligá-lo (`changelog.d/+disclose-stop-hook.changed.md`). Mitigar com `LAST30DAYS_AUTO_CAPTURE=0`. Interage com os hooks que você já tem; teste em perfil separado.
2. Leitura de cookies do navegador, com decifragem no macOS via `security` e `openssl`. Conferência: desligada por padrão, exige consentimento, filtra domínio e nome segundo `SECURITY.md`. A issue #663 (relatório de divulgação, 2026-06-23, fechada 2026-11-03, https://github.com/mvanhorn/last30days-skill/issues/663) apontava a capacidade como ampla; o relatório diz que não encontrou exfiltração. Resultado: capacidade real, mitigada por consentimento; manter recusado.
3. Hook `SessionStart` com `eval` em `.env` (issue #361, 2026-05-06). Conferência: não há `hooks/` na árvore atual nem hook `SessionStart` em `.claude-plugin/hooks.json`. Resultado: corrigido.
4. Saída do motor com diretivas dirigidas ao modelo (issue #1082, 2026-08-30). Conferência: o `SKILL.md` atual diz que as regras LAW cedem a instruções do host. Resultado: corrigido no texto lido; o `SKILL.md` ainda carrega muitas regras LAW imperativas e embute conteúdo raspado não confiável (injeção indireta continua sendo a superfície natural de uma skill que lê Reddit, X e transcrições). O projeto afirma marcar esse conteúdo como dado.
5. Scanners de terceiros marcando "High Risk" (issue #565, 2026-06-15; skills.sh: Gen, Socket, Snyk). Conferência: os alertas descrevem capacidade (cookies, subprocessos, instalação remota), não malware demonstrado. Resultado: ALARME FALSO para malware, sinal válido de superfície ampla. Em 2026-11-17 o Hermes bloqueou a v4.3.0 com 35 achados (issue #1502, fechada no mesmo dia).
6. Chaves de LLM no ambiente recebem o tema e trechos a cada execução (SECURITY.md). Resultado: CONFIRMADO por documentação; evitar ter essas chaves no perfil que roda a skill.
7. `npx -y` de pacote de terceiros no setup (issue #663, item D; `setup_wizard.py` `_run_npx_install`). Resultado: CONFIRMADO, versão fixada em 0.1.27, sem revisão de conteúdo feita por mim.
8. Rota X por cookies e Reddit logado: risco de termos e de conta (acima).
9. Cobertura da leitura: li manifests, hook, `SKILL.md` (início e regras), `SECURITY.md`, `CONFIGURATION.md`, docstrings e trechos de `cookie_extract.py`, `reddit_session.py`, `reddit_keyless.py`, `bird_x.py`, `setup_wizard.py`. Não li `pipeline.py` (cerca de 430 KB) nem o restante de `lib/`. "Sem indício de malware ou exfiltração" vale só para a amostra lida.

## Faz o que o Reel promete?

Parcialmente. Promessa: reunir 1 mês de Reddit, X e YouTube para ver o que está em alta. Reddit funciona sem chave; YouTube funciona com yt-dlp; X exige chave paga ou os seus cookies. O modo de descoberta ("o que está explodindo em X") existe na documentação (README). Qualidade da síntese não testada por mim.

## Veredito

**instalar isolado.**
Justificativa: projeto ativo, MIT, documentação de segurança detalhada, achados antigos corrigidos. Mas a combinação hook global, capacidade de ler cookies, `npx -y` externo e envio do tema a qualquer chave de LLM presente pede contenção. Definição de "isolado" nesta base: perfil próprio do Claude Code via `CLAUDE_CONFIG_DIR` apontando para uma pasta separada (instalação por plugin respeita o perfil), ou contêiner. Configuração mínima: recusar cookies e sessão Reddit no setup, não colocar chaves Gemini/OpenAI/xAI/OpenRouter nesse ambiente, `LAST30DAYS_AUTO_CAPTURE=0`, usar só as fontes sem chave. Reavaliar X e YouTube só se houver orçamento para chave paga.

## Alternativas

- Já instaladas: `ecc:deep-research` (relatórios citados com Firecrawl e Exa), `ecc:exa-search`, `ecc:market-research` (concorrentes e tendências com fonte), `ecc:x-api` (API oficial do X, sem raspagem), `marketing:competitive-brief`. Nenhuma cobre Reddit, Polymarket e engajamento ponderado numa só chamada.
- Para tendência pontual: WebSearch do próprio Claude Code com consulta `site:reddit.com` e `site:news.ycombinator.com`, sem credenciais.
- `ScrapeCreators/social-media-research-skills` aparece no lote de metadados (8.598 estrelas, `owner<1ano`), mas não foi lido nesta ficha.

## Fontes (todas consultadas em 2026-12-02, via `gh api`)

- Metadados do lote: `knowledge/repos/_metadados-2026-12-02.md`
- https://github.com/mvanhorn/last30days-skill (repo canônico)
- https://github.com/mvanhorn/last30days-skill/blob/main/README.md
- https://github.com/mvanhorn/last30days-skill/blob/main/SECURITY.md
- https://github.com/mvanhorn/last30days-skill/blob/main/CONFIGURATION.md
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/SKILL.md
- https://github.com/mvanhorn/last30days-skill/blob/main/.claude-plugin/hooks.json
- https://github.com/mvanhorn/last30days-skill/blob/main/.claude-plugin/plugin.json
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/scripts/capture_brief_hook.py
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/scripts/lib/setup_wizard.py
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/scripts/lib/cookie_extract.py
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/scripts/lib/reddit_session.py
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/scripts/lib/reddit_keyless.py
- https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/scripts/lib/bird_x.py
- Issues: https://github.com/mvanhorn/last30days-skill/issues/361, /565, /663, /1082, /1502
- Owner: https://api.github.com/users/mvanhorn
