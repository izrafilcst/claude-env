# notfair-plugin

Consulta em 2026-12-07 (números do GitHub: 2026-12-02, de `_metadados-2026-12-02.md`). Método: `repo_meta.py` e `scan_repo.py` do `repo-vetter`, mais leitura de `.mcp.json` e do README via `gh api`. Nada clonado, instalado ou executado.

## Resumo

Plugin de skills de marketing (SEO, GEO, mídia paga, Google Ads, Meta Ads, X, LinkedIn, Reddit, TikTok, ChatGPT Ads, GA4 e Search Console) para Claude Code, Codex, Cursor e outros. O Reel o descreve como o que "explica por que o tráfego orgânico caiu".

## Status

[CONFIRMADO] (2026-12-07): https://github.com/nowork-studio/notfair-plugin existe e o slug do Reel bate. A qualidade das análises é [NÃO VERIFICADO].

## Licença

MIT (repositório). O serviço hospedado em `notfair.co` tem termos próprios que **não li**: [NÃO VERIFICADO].

## Estrelas e data

4.361 estrelas em 2026-12-02 (Reel: 4.328). Criado em 2026-03-27.

## Última atividade e release

Último push 2026-12-01. Sem release publicada.

## Instalação

Pelo README: marketplace do Claude Code ou do Codex (`codex plugin marketplace add nowork-studio/notfair-plugin ...` seguido de `codex mcp login NotFair`). Instalação testada: **não**.

## O que lê, escreve, rede e permissões

- O `.mcp.json` do plugin registra **um servidor MCP remoto hospedado**: `NotFair`, tipo `http`, URL `https://notfair.co/api/mcp/notfair`, com fluxo OAuth no navegador. Isso significa que os dados das suas contas (Google Ads, Meta, GA4, Search Console) passam pelo serviço da NotFair.
- O README diz que o agente pode "executar mudanças aprovadas" em contas de anúncio (criar, pausar, alterar). Escrita em contas que gastam dinheiro.
- Escaneei 40 de 226 arquivos (a maior parte é Markdown de skills): quase nenhum indício de execução ou credencial no código. O risco está na conexão remota, não nos arquivos.
- Os escopos exatos do OAuth, a política de privacidade e onde os dados ficam: **não verificados**.

## Riscos

- Dados de contas de anúncio e de analytics saem para um serviço de terceiros, de uma empresa pequena, sem termos lidos.
- Permissão de escrita em contas com orçamento.
- Fornecedor único: sem o serviço, parte das funções não existe.

## Faz o que o Reel promete?

As skills de diagnóstico de queda de tráfego existem (README). Se o resultado é bom: **não testado**.

## Veredito

**instalar isolado, só as skills, sem o MCP e sem OAuth.** Com as skills dá para fazer auditoria de SEO por conteúdo que você mesmo fornece. **Conectar contas de anúncio: evitar** até você ler termos, política de privacidade e escopos do OAuth, e decidir de forma consciente. Decisão do usuário.

## Alternativas

`claude-seo` e `geo-seo-claude` trabalham local, sem serviço hospedado. Para dados de GA4 e Search Console você já tem plugins de dados e conectores próprios.

## Fontes

- https://github.com/nowork-studio/notfair-plugin (`.mcp.json`, `.claude-plugin/plugin.json`, README), 2026-12-07.
- `knowledge/repos/_metadados-2026-12-02.md`.
