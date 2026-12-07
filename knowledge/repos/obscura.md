# Obscura (h4ckf0r0day/obscura)

Consulta em 2026-12-02. Somente leitura (`gh api`, `gh search`, WebFetch). Nada foi clonado, baixado, compilado ou executado.
Números de estrelas, licença, datas e release vêm só de `knowledge/repos/_metadados-2026-12-02.md`. Os demais números trazem a fonte [Sn] da seção Fontes, todos consultados em 2026-12-02.
Conteúdo de README, docs, issues e site foi tratado como dado. Nenhum deles pediu ação fora do esperado; os comandos de instalação estão descritos, não executados.

## Resumo

- O Reel "Obscura vs Chrome" cita `h4ckf0rday/obscura`. Esse owner não existe. O projeto real é `h4ckf0r0day/obscura` (com zeros), browser headless em Rust, com V8 embutido, protocolo CDP (Puppeteer/Playwright), servidor MCP e modo "stealth" (anti-detecção).
- Não encontrei outro repositório "original": todos os demais com nome parecido são plugins, wrappers, mirrors ou projetos sem relação, criados depois ou de outro assunto.
- Os números do Reel (30 MB, 80 ms, 40 vs 3 páginas por segundo, 112 MB vs 4,1 GB) existem, mas vêm do repo de benchmark do próprio projeto, não do README principal. São medidas dos autores, com o pico mais favorável escolhido pelo Reel.
- Sinais de alerta moderados, sem prova de má-fé: owner com conta de 15 dias na criação do repo, equipe sem identidade pública, release sem assinatura, estrelas não verificáveis por amostra (a API de stargazers devolveu 404 neste ambiente), foco declarado em evasão de bot.
- Não achei telemetria, chamada de rede oculta nem script de instalação suspeito na leitura parcial. O próprio SECURITY.md manda rodar sob container ou VM.
- Veredito provisório: **instalar isolado**, só depois do teste do próximo computador.

## Status

- [CONFIRMADO] em 2026-12-02: o repositório existe e é o projeto que o Reel descreve (Rust, Apache-2.0, browser headless, números do benchmark batem com o repo `obscura-benchmark`). URL canônica: https://github.com/h4ckf0r0day/obscura
- [NÃO VERIFICADO]: segurança, desempenho real, autenticidade das estrelas, identidade das pessoas por trás.
- Slug do Reel `h4ckf0rday/obscura`: não existe. Variantes `h4ckforday`, `hackforday`, `h4ckf0rd4y`, `h4ckfOrday` também retornam 404 em `users/<nome>` [S2]. O nome `h4ckf0rday` está livre, então um terceiro pode registrá-lo (risco de typosquatting).

## Licença

Apache-2.0 (metadados). O arquivo `LICENSE` existe no repo [S1]. O README promete motor aberto "sem funcionalidade bloqueada", ao lado de um produto hospedado futuro (Obscura Cloud, lista de espera) [S6]. As dependências em `deny.toml` seguem lista de licenças permissivas [S9].

## Estrelas e data

- Estrelas: 38.626 em 2026-12-02 (metadados). Criado em 2026-04-13. Flags dos metadados: `novo+muitas-estrelas` e `owner<1ano`. A nota de calibração diz que a primeira flag, sozinha, é fraca, e pesa mais combinada com `owner<1ano`. As duas valem aqui.
- Ritmo médio: 38.626 estrelas em 233 dias = cerca de 166 por dia.
- Agregador terceiro (Trendshift, via WebFetch, baixa confiança): +10.373 estrelas em 61 dias (3 out a 2 dez), ou cerca de 170 por dia, com picos de +1.087 (9 nov) e +1.085 (13 nov), medalha #1 diário e #1 semanal em algum momento [S15]. Crescimento constante, sem salto isolado fora do padrão de repos em alta. Isso não prova que as estrelas são orgânicas.
- Outros sinais de uso [S1, S4, S5, S14]:

| Indicador | Valor | Leitura |
|---|---|---|
| Forks | 3.106 (8,0% das estrelas) | coerente com uso real |
| Commits | 1.872 | atividade alta |
| Contribuidores (API, com anônimos) | 120 | Trendshift mostra 31, contagem diferente |
| PRs mesclados | 727 | revisão ativa |
| Issues abertas / fechadas | 172 / 562 | uso real, bugs reais |
| PRs abertos / fechados | 148 / 853 | fila grande de PRs abertos |
| Discussões | 22 | poucas |
| Downloads somados de 21 releases | 490.215 | inclui bots e CI |
| Pulls da imagem Docker | 124.772 | uso real provável |

- Concentração de autores [S5]: SGavrl tem 1.376 commits (cerca de 73%), mnaza 95, o owner h4ckf0r0day 34. Bus factor de cerca de 2 pessoas. CODEOWNERS lista só os dois [S9].
- Amostra de plausibilidade das estrelas: **não foi possível**. O comando `gh api -H "Accept: application/vnd.github.star+json" "repos/h4ckf0r0day/obscura/stargazers?per_page=10&page=N"` retornou HTTP 404 para N = 8, 1900 e 3850. Também deu 404 em `cli/cli`, `mvanhorn/last30days-skill` e `h4ckf0r0day/obscura-benchmark`, e a query GraphQL `stargazers(first:5){totalCount}` devolveu 0. A página web `/stargazers` também deu 404. Parece limitação do ambiente, não do repo. Pendente para o próximo computador. [NÃO VERIFICADO]
- Indício substituto, não é amostra de stargazers: 30 contribuidores (1 a cada 3, excluindo os dois maiores). 28 de 30 contas foram criadas antes de 2026 (a mais antiga de 2009), 1 foi criada depois do repo, 4 têm 2 repos públicos ou menos [S5]. Contribuidores são mais difíceis de forjar que estrelas, mas são outra população.

## Última atividade e release

- Último push: 2026-12-02. Release mais recente: v0.2.8, publicada em 2026-11-30 (metadados).
- 21 releases entre v0.1.0 (2026-04-13) e v0.2.8, cerca de uma a cada duas semanas desde julho [S4]. As releases até v0.1.8 (2026-06-11) foram criadas pelo owner. De v0.1.9 (2026-06-24) em diante, por SGavrl [S4].
- Issue aberta em 2026-12-02 [S20]: o projeto está vivo.
- Release de binários prebuilt, sem assinatura. O workflow publica tar.gz e zip de 5 plataformas e um arquivo `SHA256SUMS`, gerados pelo mesmo pipeline [S9]. Isso prova integridade do download, não autenticidade. Não há cosign, atestado de proveniência nem `id-token` no `release.yml`. A consulta de attestations pela API deu 404, resultado inconclusivo neste ambiente.
- Pontos positivos do CI [S9]: ações fixadas por SHA, job de `cargo deny` antes do build, job de publicação sem checkout do código, smoke test dos binários.
- Binário de referência (API, 2026-12-02): `obscura-x86_64-linux.tar.gz`, 72.326.697 bytes, `sha256:f651a7f478affbc386d2b1a64b8583893b7d81760fb00de7b1ce75a7f8c244ec` [S4].

## Quem é o repo original e por quê

Conclusão: `h4ckf0r0day/obscura` é o original. Evidências:

1. Pesquisa por "obscura", "obscura headless browser", "obscura mcp", "obscura rust headless" e variantes [S19]. O repo é o primeiro em estrelas e o mais antigo do conceito. `fork: false`. Os outros repos do conceito são derivados, todos criados depois ou sem relação:
   - plugins e wrappers: `epicsagas/obscura-plugin`, `SmongsDev/Obscura-MCP-Rust`, `Metadrama/obscura-mcp`, `FelipeOFF/obscura-skill`, `SGavrl/hermes-plugin-obscura`, `HarshVz/obscura-node`;
   - **mirror**: `p75w4xt8mt-bit/obscura` (descrito como cópia, não é fork, criado em 2026-11-04, 3 estrelas, sem releases, README idêntico apontando para o original);
   - instaladores e binários de terceiros: `zexjpg/obscura-termux-install`, `chegger/node-obscura-aws-lambda`, `asg888y/obscura-cookie-build`;
   - verificação independente: `collectivewinca/obscura-verification` (ver seção das alegações);
   - sem relação: `Sovereign-Engineering/obscuravpn-client`, `guardianproject/ObscuraCam`, `pauljoda/Obscura` (media server), `assemblew/Obscura` (ofuscação de código) e outros.
2. Links cruzados que fecham [S1, S6, S12, S13, S14]:
   - campo `homepage` do repo e README apontam para https://obscura.sh;
   - obscura.sh aponta de volta para `github.com/h4ckf0r0day/obscura`;
   - o blog da Cloudflare (post de 2026-08-06) diz que a "inspiração inicial" do Kitesurf veio do obscura e linka o repo do `h4ckf0r0day`. O README diz que a Cloudflare "começou portando o Obscura para Workers", e o blog só confirma a inspiração, não o port;
   - namespace Docker Hub `h4ckf0r0day/obscura` registrado em 2026-05-13, com 124.772 pulls;
   - repo irmão `h4ckf0r0day/obscura-benchmark` e `SGavrl/hermes-plugin-obscura` apontam para o mesmo repo.
3. Owner: conta `h4ckf0r0day` criada em 2026-03-29 (15 dias antes do repo), 6 repos públicos, 612 seguidores, segue 1 conta, sem nome, empresa nem organização [S2]. Dois outros repos do owner são de 2026-04-04 (um perfil e um "reCaptchaV3-Invisible-Solver" com 65 estrelas, tema de evasão de CAPTCHA) [S2].
4. Co-mantenedor `SGavrl`: conta criada em 2026-04-20 (7 dias depois do repo), bio diz "Co-founder of Obscura", autor da maior parte dos commits e das releases desde v0.1.9 [S3, S4, S5].
5. Lacunas: obscura.sh não nomeia pessoas nem empresa e não traz comandos de instalação [S12]. A conta X `@obscura_sh` citada no README não foi verificada (x.com não acessível). A página mostrava "16,2k estrelas", valor defasado frente às 38.626 dos metadados.

## Instalação (como o projeto manda)

Testada: não, pendente para o próximo computador.

O Reel mostra só `claude mcp add obscura`. Isso é incompleto: o comando exige nome e comando (ou URL), e o Obscura precisa existir como binário antes. O que o projeto documenta [S7]:

1. Baixar o binário da release (Linux x86_64 como exemplo; há ARM64 Linux, macOS Intel e Apple Silicon, Windows zip):
   ```
   curl -LO https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz
   tar xzf obscura-x86_64-linux.tar.gz
   ./obscura --version
   ```
   Variantes por sufixo: sem sufixo (render), `-stealth`, `-no-render`, `-no-render-stealth`, `-webgl-preview` (Linux x86-64, precisa de `bubblewrap`).
2. Registrar no Claude Code (docs do projeto): `claude mcp add obscura /path/to/obscura mcp`.
3. Forma da documentação do Claude Code, que usa `--` para separar as opções do Claude dos argumentos do servidor [S18]: `claude mcp add [options] <name> -- <command> [args...]`. Com flags do Obscura, o provável é `claude mcp add --transport stdio obscura -- /path/to/obscura mcp --stealth`. Não testado.
4. Docker (CDP, não MCP): `docker run -d --name obscura -p 127.0.0.1:9222:9222 -e OBSCURA_CDP_TOKEN h4ckf0r0day/obscura`, com o token gerado por `openssl rand -hex 32`. Imagem distroless, usuário 65532. Uso do MCP dentro do container não está documentado. [NÃO VERIFICADO]
5. Compilar: `cargo build --release -p obscura-cli --bins --features render` (ou `render,stealth`). O README diz que o V8 "compila do zero em cerca de 5 minutos". Na leitura do `build.rs` do crate `v8` 150.4.0 (do `Cargo.lock`), o padrão é baixar uma biblioteca estática prebuilt de `github.com/denoland/rusty_v8/releases`, a menos que `V8_FROM_SOURCE` esteja definido [S17]. Não achei verificação de hash nesse download. Nem `.cargo/config.toml` nem o Dockerfile definem `V8_FROM_SOURCE`.
6. Outros canais citados (Scoop, `yay -S obscura-browser`, `nix-env -iA nixpkgs.obscura`): empacotamento de terceiros. O manifest Scoop do repo tem hash e aponta v0.2.7. AUR e nixpkgs não consegui verificar (AUR bloqueou a consulta, busca do Nix exige JavaScript). [NÃO VERIFICADO]

Não existe `curl | sh` nos docs lidos. Não existe pacote oficial em npm ou crates.io (ver Riscos).

## O que lê, escreve, rede e permissões

Leitura parcial e estática. **Não é auditoria.** Arquivos lidos: README, SECURITY.md, docs (Installation, MCP, stealth, variáveis de ambiente, persistência, produção), `Cargo.toml` raiz e de 4 crates, `Cargo.lock` (496 pacotes), `deny.toml`, `.cargo/config.toml`, `build.rs` de cli, mcp e js, `release.yml`, `docker.yml`, Dockerfile, CODEOWNERS, manifest Scoop. Grep (sem leitura integral) em `obscura-mcp`, `obscura-net`, `obscura-ssrf`, `obscura-cli`, `obscura-js` (inclui `ops.rs`, `runtime.rs`, `bootstrap.js`), `obscura-cdp` (server e 3 domínios), `obscura-browser`, `obscura-webgl`. Não lidos: `obscura-render`, `obscura-dom`, `vendor/*` (taffy, cosmic-text, wreq-util, dependências por path), testes.

**Dependências.** 482 dos 496 pacotes vêm do registro crates.io, 14 são do próprio workspace e do `vendor/`, nenhuma fonte git. Nomes diretos normais: tokio, reqwest, clap, serde, html5ever, deno_core 0.412, tiny-skia, wreq 6.0.0-rc.29 (pré-lançamento, BoringSSL, só no modo stealth). Crates que eu não conhecia: `deno_v8` e `v8x` (entram via `deno_core`). Conferi no crates.io: `deno_v8` publicado por `denobot` (repo denoland/deno), `v8x` com donos `denobot` e a equipe `denoland` [S16]. Sem crate suspeito pelo nome, mas não revisei os 482 um a um. Os crates em `vendor/` são path dependencies, fora do alcance prático do `cargo deny` (inferência). Um ponto a comparar com o upstream: `vendor/wreq-util`.

**build.rs.** `obscura-cli` e `obscura-mcp` só leem variáveis de ambiente de versão e rodam `git rev-parse`. `obscura-js` gera o snapshot do V8 e, em cross-compile Android, chama um `cross-mksnapshot` local. Nada de download nesses três. O download do V8 prebuilt está no crate `v8`, não no código do projeto.

**Rede.**
- Só vai a destinos que a página ou o agente pedem, mais proxy configurado.
- Único host fixo fora de testes que achei: `api.keenable.ai`, e só se `OBSCURA_WEB_SEARCH=keenable` estiver definido (adiciona a ferramenta `web_search`, que envia a consulta a esse terceiro). [S7]
- Não achei telemetria, analytics próprio nem verificação de atualização. Os acertos de "analytics" são URLs de teste da lista de bloqueio de trackers. Busca nas issues por "telemetry", "malware" e "antivirus" só deu falsos positivos de texto.
- SSRF: por padrão bloqueia loopback, redes privadas, link-local e endpoints de metadados de nuvem, com checagem também na resolução de DNS. Opt-in com `--allow-private-network`. `robots.txt` não é respeitado por padrão (`--obey-robots`). [S7]
- Servidor CDP e MCP-HTTP fazem bind em 127.0.0.1 por padrão. Em bind não loopback exigem token de pelo menos 32 bytes. Há lista de origens permitidas. [S7]

**Disco.**
- Escreve só onde o usuário manda: `--output`, `--screenshot`, `--ready-file`, `--storage-dir`.
- `--storage-dir` guarda `cookies.json` em texto puro (modo 0600 no Unix) e `localStorage/*.json`. O doc avisa que isso equivale a um cofre de sessões. O MCP também tem ferramentas de exportar e restaurar estado de storage.
- `file://`: bloqueado por padrão em CDP e MCP. A CLI `fetch` e `--dump original` liberam `file://` por design, para o usuário local. Há testes no código MCP que recusam `file:///etc/passwd` e que impedem um clique em link `file://` plantado por página hostil. Só vale depois de testar no binário real.

**Permissões e modelo de ameaça.**
- Executa JavaScript de páginas não confiáveis dentro do processo (V8 em processo). O SECURITY.md diz que as proteções internas não substituem isolamento do SO e manda usar container ou VM com rede restrita.
- A ferramenta MCP `browser_evaluate` roda JS arbitrário na página, e `browser_fill`, `browser_click` e cookies agem em sessões logadas.
- Modo stealth: perfil padrão "Windows Chrome", `navigator.webdriver = false`, `isTrusted = true`, mascaramento de funções nativas, fuso padrão Europe/Berlin, bloqueio de 3.520 domínios de trackers. Isso é uso e política de sites (termos de serviço), não malware.
- Imagem Docker: distroless, usuário não root, tag `latest` sem digest fixado.

## Alegações do Reel vs README

Os números do Reel vêm do README do repo `obscura-benchmark` [S10], não do README principal [S6]. O principal só traz 51 ms (HTML estático), 84 ms (JS + XHR) e 78 ms (scripts dinâmicos) contra Chrome em torno de 500 a 800 ms.

| Alegação do Reel | O que a fonte diz | Situação |
|---|---|---|
| 30 MB por página | benchmark: 30 MB (React), 30 (Preact), 31 (Vue), mediana de 27 MB em 33 fixtures, processo frio, perfil sem render | confere, medida dos autores |
| 80 ms por carga | benchmark: 81 ms (React), 45 (Preact), 86 (Vue). README principal: 51, 84, 78 ms | confere em ordem de grandeza |
| Chrome 190 MB, 0,5 a 0,7 s | benchmark: 190 MB, 745 a 815 ms. README principal: cerca de 500 a 800 ms | confere aproximadamente |
| Startup do Chrome cerca de 2 s | sem fonte achada. O verificador independente mediu cerca de 100 ms (Chrome) e cerca de 30 ms (Obscura) | [NÃO VERIFICADO] |
| 40 páginas/s vs 3, com 4 workers | benchmark: Obscura 40 pg/s com 112 MB, Chrome 3,0 pg/s | confere, mas é o pico: com 8 workers o Obscura cai para 18 pg/s (159 MB), com 1 worker fica em 12 pg/s |
| 112 MB vs 4,1 GB | benchmark: 112 MB vs **4,2 GB** | diferença de 0,1 GB, causa desconhecida |
| "Sem tela, sem abas, só o engine" | o MCP expõe `browser_tab_*`, screenshot e PDF, e o projeto tem motor de render próprio | impreciso |
| "Grátis, Apache-2.0" | metadados: Apache-2.0. README: produto hospedado futuro | motor livre confirmado |
| `claude mcp add obscura` | docs: `claude mcp add obscura /path/to/obscura mcp` | incompleto |
| Método reproduzível | existe: `obscura-benchmark` com `scripts/run-compare.sh` (`OBSCURA_BIN`, `CHROME_BIN`), commit fixado (`01e1caa3`, pass de 2026-09-11) | existe, não reproduzido por mim |

Ressalvas do próprio benchmark e de terceiros:
- Comparação com Chrome em processo frio, que o benchmark chama de pior caso do Chrome. Chrome em produção reaproveita um browser entre abas.
- Em 98 páginas reais, a **mediana de latência do Obscura foi 5,2 s contra 2,1 s do Chrome**; memória 64,2 MB vs 201,2 MB; renderizou 94 de 98 contra 85 de 98 (Chrome barrado por anti-bot em IP de datacenter, segundo os autores). O Reel omite a latência.
- Conformidade WPT, tier Core: 83,3% dos subtestes (327.094 de 392.547). Tier Full: 67,6%.
- Quem mede é o próprio projeto (SGavrl tem 22 commits no repo do benchmark).
- Verificação independente `collectivewinca/obscura-verification` (v0.1.1, Windows, 2026-04-27, repo com 0 estrelas): mediu 294 ms (estático) e 1.405 ms (JS/XHR) contra os 51 e 84 ms do README, e conclui que o Obscura é cerca de 4x mais rápido que o Chrome, mas não 10x ou mais. O repo versiona um `.exe`: não baixar. Indício fraco: uma máquina, versão antiga.

Limites declarados pelo projeto:
- Render próprio ainda evolui: CSS de cauda longa, algumas Web APIs, reprodução de mídia e rasterização de fontes podem diferir do Chromium [S6]. PDF é raster, sem texto selecionável [S7]. WebGL só no preview Linux x86-64 com bubblewrap; nos builds normais `getContext('webgl')` devolve `null` [S7].
- JS pesado: orçamento de execução de scripts de 30 s por padrão, ajustável por `OBSCURA_SCRIPT_DEADLINE_MS`. O README cita SPAs React, Vue e Angular pesadas como caso que pode precisar de mais tempo [S6].
- Anti-bot: o stealth **não** resolve desafios interativos da Cloudflare, Datadome e Akamai, nem CAPTCHAs, nem limitação por IP, nem fingerprint passivo de TCP/IP [S7].
- Login: há exemplo de formulário com cookies no README. Persistência de sessão guarda cookies em texto puro.
- Issues relevantes [S20]: #21 (stealth falha contra Kasada e Akamai, fechada com a resposta de que Kasada é "difícil"), #1510 (aberta: `fetch` de artigo da Wikipedia estoura 30 s enquanto curl carrega), #606 (aberta: texto chinês em screenshot), #1756 (aberta, 2026-12-01: `navigator` tem 26 propriedades próprias, o Chrome tem 0, detectável), #1695 (aberta: HTTPS no Windows ignora o armazém de certificados do sistema).

## Riscos

- **Typosquatting e nomes parecidos.** O owner do Reel (`h4ckf0rday`) está livre para registro. O mirror `p75w4xt8mt-bit/obscura` copia o README (conta de 2026-01-09, 13 repos, 1 seguidor) e pode ser usado para trocar o código. Instaladores e binários de terceiros (Termux, AWS Lambda, build com PR #114) existem e não devem ser usados. No npm, `obscura` é um pacote vazio de 2019 de outra pessoa (v1.0.0); no crates.io, `obscura` é uma biblioteca de raytracing de 2019 [S16]. `npx obscura`, `npm i obscura` e `cargo install obscura` instalariam a coisa errada.
- **Owner novo e equipe sem identidade pública.** Conta do owner de 15 dias na criação do repo (flag `owner<1ano`). Co-mantenedor com conta criada 7 dias depois do repo e cerca de 73% dos commits. obscura.sh não nomeia ninguém. Bus factor 2.
- **Estrelas.** Crescimento contínuo e muitos sinais de uso real (forks, downloads, pulls, contribuidores antigos), mas a amostra de stargazers não foi possível. Combinação `novo+muitas-estrelas` com `owner<1ano` pede a amostra antes de confiar.
- **Binários prebuilt sem assinatura.** `SHA256SUMS` vem do mesmo pipeline que os binários. O pacote `-webgl-preview` embute bibliotecas de runtime baixadas via Playwright (com hash no CI). A imagem Docker usa `latest` sem digest. A compilação baixa o V8 prebuilt do crate `v8` sem verificação de hash, mesmo no caminho "from source".
- **Execução de JS não confiável em processo**, sem sandbox de SO. Isolar por container ou VM é recomendação do próprio projeto.
- **Foco em evasão de bot e conflito de interesse comercial.** Stealth declarado, owner com repo de solver de reCAPTCHA v3, patrocinadores que vendem proxy residencial com códigos de desconto no README, e um colaborador com conta de um dos patrocinadores (`alkaz-nodemaven`, 3 commits). Risco de termos de serviço e de uso, não evidência de malware.
- **Dependências em pré-lançamento** (`wreq` rc, `wreq-util` vendorizado e fixado em rc.12) e 4 avisos RustSec de "sem manutenção" ignorados no `deny.toml`.
- **Qualidade.** 172 issues e 148 PRs abertos, bugs de compatibilidade em páginas reais.

## Veredito provisório

**Instalar isolado.** Nada achado justifica "evitar": o código mostra controles de segurança deliberados (SSRF, token, bind em loopback, `file://` fechado, CI com ações fixadas) e não achei telemetria nem comportamento oculto. Mas não dá para "instalar" direto: owner novo, binários sem assinatura, estrelas não amostradas, JS hostil rodando em processo e foco em evasão. O próprio SECURITY.md exige container ou VM. Só o teste abaixo pode mudar isso.

O que o teste do próximo computador precisa checar:

1. Baixar apenas de `github.com/h4ckf0r0day/obscura/releases` (tag v0.2.8 ou mais nova). Nunca de mirror, `npm`, `cargo install` ou binário de terceiros.
2. Conferir `sha256sum` do arquivo contra o `digest` da API e contra o `SHA256SUMS` (isso prova integridade, não autenticidade). Referência de 2026-12-02 na seção Última atividade.
3. Rodar em Docker ou VM, sem credenciais reais, rede restrita, serviços só em 127.0.0.1, sem `--storage-dir` com logins reais.
4. Observar a saída de rede com `obscura mcp` parado e durante navegação. Esperado: só destinos pedidos, nada para `api.keenable.ai` sem `OBSCURA_WEB_SEARCH`, nenhuma checagem de atualização ou telemetria.
5. Confirmar os bloqueios pelo MCP: `file:///etc/passwd`, `http://127.0.0.1` e `http://169.254.169.254` devem falhar sem `--allow-file-access` e sem `--allow-private-network`.
6. Rodar `claude mcp add` (forma do projeto e forma com `--`) e `claude mcp list`; ver se as ferramentas `browser_*` aparecem. Fixar a sintaxe final.
7. Rodar `obscura-benchmark` (`scripts/run-compare.sh`) em host ocioso, com Chrome reaproveitando abas e com Playwright, em pelo menos 3 sites reais: uma SPA pesada, um site atrás de Cloudflare ou Akamai e um fluxo com login. Registrar memória, latência e taxa de sucesso.
8. Refazer a amostra de stargazers (no máximo 30, páginas variadas) com o comando da seção Estrelas, olhando idade, repos e seguidores das contas, e agrupamentos de contas criadas no mesmo dia. Registrar como indício.
9. Se for compilar: dentro de container, comparar `vendor/wreq-util` com o crate do crates.io, rodar `cargo deny` e `cargo audit`, e considerar `V8_FROM_SOURCE=1` (build longo) para não usar o V8 prebuilt sem hash.
10. Verificar o que ficou em aberto: conta X `@obscura_sh`, `docs.obscura.sh`, quem são as pessoas por trás, AUR `obscura-browser` e nixpkgs, só se esses canais forem usados.
11. Reconferir estrelas, última release e issues abertas no dia do teste.

## Alternativas

Existência confirmada por `gh api` em 2026-12-02. Estrelas e licença destas alternativas não vêm do arquivo de metadados.

- Playwright com Chromium headless: https://github.com/microsoft/playwright. Padrão do mercado, mais pesado em memória e tempo de início.
- Playwright MCP, servidor MCP oficial da Microsoft: https://github.com/microsoft/playwright-mcp. É o equivalente direto do `claude mcp add` para Chromium.
- Puppeteer: https://github.com/puppeteer/puppeteer.
- Lightpanda, browser headless leve para IA e automação, em Zig: https://github.com/lightpanda-io/browser. Segundo a API, licença AGPL-3.0 (conferir se serve ao seu uso antes de adotar).
- agent-browser, CLI de automação de browser para agentes, em Rust: https://github.com/vercel-labs/agent-browser. Qual engine usa por baixo: [NÃO VERIFICADO].
- browser-use, biblioteca Python de agente de navegador: https://github.com/browser-use/browser-use. É camada de agente, não engine.
- Cloudflare Kitesurf, citado no blog da Cloudflare como browser agent-first: não confirmei se há projeto público ou instalável. [NÃO VERIFICADO]

## Fontes

Todas consultadas em 2026-12-02.

- [S1] https://api.github.com/repos/h4ckf0r0day/obscura (forks, issues, PRs, discussões, árvore de arquivos, community profile) e https://github.com/h4ckf0r0day/obscura
- [S2] https://api.github.com/users/h4ckf0r0day e https://api.github.com/users/h4ckf0r0day/repos
- [S3] https://api.github.com/users/SGavrl
- [S4] https://api.github.com/repos/h4ckf0r0day/obscura/releases (21 releases, assets, digests, downloads)
- [S5] https://api.github.com/repos/h4ckf0r0day/obscura/contributors e `.../commits?per_page=1` (total de commits pela paginação)
- [S6] https://github.com/h4ckf0r0day/obscura/blob/main/README.md
- [S7] docs do repo: https://github.com/h4ckf0r0day/obscura/tree/main/docs (Installation, Use-the-MCP-server, Configure-stealth-and-proxies, Environment-variables, Persist-cookies-and-storage, Run-in-production-at-scale)
- [S8] https://github.com/h4ckf0r0day/obscura/blob/main/SECURITY.md
- [S9] https://github.com/h4ckf0r0day/obscura/tree/main/.github/workflows (release.yml, docker.yml), Dockerfile, Cargo.toml, Cargo.lock, deny.toml, .cargo/config.toml, .github/CODEOWNERS, crates/*/Cargo.toml e build.rs, scoop/obscura.json
- [S10] https://github.com/h4ckf0r0day/obscura-benchmark (README)
- [S11] https://github.com/collectivewinca/obscura-verification (README, não baixado)
- [S12] https://obscura.sh
- [S13] https://blog.cloudflare.com/kitesurf/ (post de 2026-08-06)
- [S14] https://hub.docker.com/v2/repositories/h4ckf0r0day/obscura
- [S15] https://trendshift.io/repositories/25837 (agregador terceiro, via WebFetch)
- [S16] https://registry.npmjs.org/obscura, https://crates.io/api/v1/crates/obscura, https://crates.io/api/v1/crates/deno_v8, https://crates.io/api/v1/crates/v8x
- [S17] https://github.com/denoland/rusty_v8 (`build.rs` na tag v150.4.0)
- [S18] https://code.claude.com/docs/en/mcp (sintaxe de `claude mcp add`)
- [S19] `gh search repos` com "obscura", "obscura headless browser", "obscura mcp", "obscura browser ai agents", "obscura-browser", "obscura rust headless"; https://api.github.com/repos/p75w4xt8mt-bit/obscura
- [S20] issues #21, #606, #1510, #1695, #1756 em https://github.com/h4ckf0r0day/obscura/issues
- [S21] `knowledge/repos/_metadados-2026-12-02.md` (estrelas, licença, criação, último push, release, flags)
- Reel: `insta-repos/transcricao.md` e CLAUDE.md, seção 4 (alegações e slug citados)
