# obs-mcp

Consulta em 2026-12-02. Método: somente leitura via `gh api`, WebFetch do registro npm e `gh search repos`. Nada instalado ou executado.

## Resumo

Servidor MCP em TypeScript que controla o OBS Studio pelo protocolo obs-websocket v5. Expõe cerca de 126 ferramentas (cenas, fontes, entradas, filtros, gravação, transmissão, transições, configuração, UI). Repo de Roy Shilkrot, parado desde 2025-08-26, sob GPL-2.0.

## Status

[CONFIRMADO] 2026-12-02, https://github.com/royshil/obs-mcp. Pacote npm: https://www.npmjs.com/package/obs-mcp (registro consultado em https://registry.npmjs.org/obs-mcp).

## Licença e termos

GPL-2.0 (metadados), detectada a partir do arquivo `LICENSE` (18.092 bytes, texto padrão). O `package.json` não tem campo `license` e o registro npm não declara licença na consulta (WebFetch, 2026-12-02), então a licença do pacote publicado é [NÃO VERIFICADO]. O README só diz "See the LICENSE file". Não vi cabeçalhos "ou posterior" nos arquivos lidos, então tratar como GPL-2.0 somente.

Implicações [SÍNTESE, não é parecer jurídico]:

- Uso pessoal ou interno como processo separado (MCP por stdio, `npx`): não torna o seu projeto uma obra derivada e não obriga você a publicar nada.
- Modificar e distribuir (cópia do código, pacote, imagem Docker, fork público) obriga a manter a GPL-2.0 e oferecer o código-fonte correspondente. Este repo do ambiente é público: não copie código do obs-mcp para dentro dele; só referencie o comando.
- GPL-2.0 não combina com Apache-2.0 no mesmo trabalho derivado. Não misture o código dele em projetos Apache.
- Como o projeto está parado, o caminho para qualquer correção é um fork seu, permitido pela GPL, que continua GPL-2.0.

## Estrelas e data

176 estrelas (total em 2026-12-02, metadados). Criado em 2025-03-22. Não aparece nos Reels com número de estrelas.

## Última atividade e release

Último push 2025-08-26 (metadados), commit 314e7c0 (merge do PR #4). Sem release no GitHub (metadados). No npm: 1.0.0 (2025-07-02), 1.0.1 (2025-07-03) e 1.1.0 (2025-08-26, dist-tag `latest`); mantenedores `zeke` e `royshilkrot` (registro npm, 2026-12-02). Issues e PRs abertos (`gh api`, 2026-12-02): issue #9 (2026-11-11) diz que o npm 1.1.0 não inclui a correção do PR #4 e o servidor ainda encerra quando o OBS não está aberto; PR #10 (2026-11-11, modo de conexão sob demanda), PRs #5 e #6 (2026-04-02, formato MCPB e `registerTool`). Nenhum respondeu ou entrou: confirma repo sem manutenção ativa.

Divergência fonte contra publicado: o `package.json` do `main` diz versão 1.0.1, o npm tem 1.1.0. O conteúdo do tarball do npm não foi lido, então o que roda via `npx` pode diferir do código que li.

## Preço

Não se aplica (código aberto). Exige OBS Studio 31 ou superior com o WebSocket ligado e Node 16 ou superior (README).

## Instalação

Comando do README (testada: não): bloco de configuração do cliente MCP com `"command": "npx", "args": ["-y", "obs-mcp@latest"]` e `OBS_WEBSOCKET_PASSWORD` no `env`. O README só mostra o formato do Claude Desktop; o equivalente para Claude Code (`claude mcp add`) não está documentado lá. Para rodar do código: `npm run build` e `npm run start`. `@latest` com `-y` executa o que estiver publicado no momento, sem fixar versão: prefira fixar (`obs-mcp@1.1.0`) ou usar um fork seu. Existe também uma implementação Python legada em `py_src/` (com `pyproject.toml` e `uv.lock`), não citada no README.

## O que lê, o que escreve, acessos de rede e permissões

Lidos: `package.json`, `src/client.ts` (autenticação e conexão), `src/server.ts` (variáveis de ambiente), `src/index.ts`, e por grep todos os 13 arquivos de `src/tools/`. Não lidos linha a linha: os arquivos de ferramentas, `py_src/`, `docs/`.

- Autenticação no OBS WebSocket: o cliente conecta em `OBS_WEBSOCKET_URL` (padrão `ws://localhost:4455`), recebe a mensagem Hello do OBS e, se o OBS pedir autenticação, calcula a resposta do protocolo v5: `secret = base64(sha256(senha + salt))` e `auth = base64(sha256(secret + challenge))`, enviada no Identify. A senha vem de `OBS_WEBSOCKET_PASSWORD`. Se o OBS exigir senha e ela não existir, o servidor falha com erro; se o OBS estiver sem autenticação, conecta sem nada. Assina todos os eventos (`EventSubscription.All`).
- Transporte: `ws://` sem TLS, e a senha fica em texto puro na configuração do cliente MCP. Aceitável em `localhost`; evite apontar `OBS_WEBSOCKET_URL` para outra máquina da rede.
- Rede: só o WebSocket do OBS. Nenhum outro acesso de rede no código lido. Logs vão para stderr (o canal stdout é do protocolo MCP).
- Escreve: no OBS, não no seu disco. Exceções: `obs-save-source-screenshot` e `obs-set-record-directory` operam com caminhos de arquivo.

Ferramentas expostas (126 contadas na leitura, em 13 grupos; um grep alternativo contou 127):

- Geral (10): versão, status, estatísticas, hotkeys, evento customizado, `obs-call-vendor-request`.
- Cenas (8) e itens de cena (7): listar, trocar, criar, remover, transformar.
- Entradas (19) e entradas de mídia (4): criar, remover, volume, mudo, configurações.
- Fontes (3): atividade e captura de tela da fonte.
- Filtros (10), transições (9).
- Gravação (9): iniciar, parar, pausar, dividir arquivo, capítulo.
- Transmissão (5): iniciar, parar, legenda.
- Saídas (17): câmera virtual, buffer de replay, saídas genéricas.
- Configuração (17): perfis, coleções de cena, vídeo, diretório de gravação e serviço de transmissão.
- UI (8): modo estúdio, abrir diálogos, monitores, projetores.

O README lista só 6 categorias; o código tem mais, então a documentação está defasada.

Contexto: 126 definições são muito texto. Nesta máquina as ferramentas MCP são carregadas sob demanda por ToolSearch, o que reduz o custo [SÍNTESE].

## Riscos

- `obs-get-stream-service-settings` devolve o objeto `streamServiceSettings` (o destino da transmissão). O doc do protocolo no repo não detalha os campos, mas nos serviços RTMP do OBS esse objeto costuma trazer a chave de stream [SÍNTESE, não testado]: se trouxer, a chave entra no contexto do modelo e nos logs da conversa. `obs-set-stream-service-settings` consegue redirecionar sua live. `obs-start-stream` entra no ar.
- Ferramentas destrutivas sem confirmação própria: remover cena, entrada, filtro, perfil e item.
- `obs-call-vendor-request` e `obs-trigger-hotkey-*` ampliam o alcance para plugins e atalhos do OBS.
- `obs-create-input` pode criar captura de tela ou de janela: o modelo passa a poder "ver" o que estiver no OBS.
- Cadeia de suprimentos: `npx -y obs-mcp@latest` sem versão fixa, mais divergência entre repo e npm, mantenedor inativo e dois mantenedores no npm.
- Sem manutenção: nenhuma correção de segurança virá. Dependências com `^` e SDK MCP `^1.0.0`.
- Licença do pacote publicado sem declaração no npm.

## Faz o que o Reel promete?

Parcialmente. O Reel descreve "Claude, MCP, OBS, gravação da UI real". As ferramentas para isso existem (criar uma entrada de captura, iniciar e parar gravação). O MCP não captura nada sozinho: o OBS precisa estar aberto, com WebSocket ligado e uma fonte de captura configurada, e o resultado em Wayland ou X11 neste Linux não foi testado. [NÃO VERIFICADO] que o fluxo ponta a ponta funcione com a versão 1.1.0 do npm.

## Veredito

**evitar.** Justificativa: GPL-2.0 sem clareza no pacote npm, projeto parado com correção pendente que o npm não contém, `@latest` sem fixação, 126 ferramentas com acesso à chave de stream e controle total do OBS por `ws://` sem TLS. Para o caso do Reel (gravar a interface real), uma ferramenta de gravação do navegador é mais simples e mais segura: o Playwright já está instalado nesta máquina e a biblioteca grava vídeo por contexto (`recordVideo`). Se o plugin MCP do Playwright instalado expõe isso: [NÃO VERIFICADO]. Use OBS só se precisar de cenas e áudio compostos; nesse caso, fixe a versão, rode em `localhost` com senha forte e bloqueie por permissão as ferramentas de stream e configuração.

## Alternativas

Resultados de `gh search repos`, 2026-12-02. Nenhum foi lido, nenhum está nos metadados; todos [NÃO VERIFICADO] e todos com poucas estrelas, então passe cada um pelo `repo-vetter` antes de usar:

- https://github.com/sbroenne/mcp-server-obs (MIT, 17 estrelas, último push 2026-11-26): automação de OBS Studio para assistentes de IA.
- https://github.com/FalcotrixHQ/obs-studio-mcp (MIT, 0 estrelas, push 2026-11-30): 60 ferramentas.
- https://github.com/aaronckj/obs-studio-mcp (MIT, 6 estrelas, push 2026-07-28): obs-websocket v5.
- https://github.com/ITchrisDEB/obs-studio-mcp (MIT, 1 estrela, push 2026-07-30): Linux, 147 ferramentas.
- https://github.com/kucharskill/mcp-obs-studio-tools (GPL-2.0, 2 estrelas, push 2026-11-30): mesma licença, mesmo cuidado.
- Sem MCP: Playwright com gravação de vídeo, ou o próprio obs-websocket por script seu.

## Fontes

- https://github.com/royshil/obs-mcp: README, `package.json`, `src/client.ts`, `src/server.ts`, `src/index.ts`, `src/tools/*`, issues #9 e #10, PRs #5 e #6, commit 314e7c0; `gh api`, 2026-12-02.
- https://registry.npmjs.org/obs-mcp (versões, datas, mantenedores), WebFetch, 2026-12-02.
- `gh search repos` por "OBS Studio MCP", "obs-mcp", "mcp-server-obs", 2026-12-02.
- Metadados: `knowledge/repos/_metadados-2026-12-02.md`.
- Reel: `CLAUDE.md` (tema 5) e `insta-repos/transcricao.md`.
