# claude-ads

Consulta em 2026-12-07 (números do GitHub: 2026-12-02, de `_metadados-2026-12-02.md`). Método: `repo_meta.py` e `scan_repo.py` do `repo-vetter`, mais leitura pontual via `gh api`. Nada clonado, instalado ou executado.

## Resumo

Skills e plugin para auditar anúncios pagos em várias plataformas, do mesmo autor do `claude-seo`. 436 arquivos: `plugins/` (188), `tests/` (150), `mods/` (32). O Reel o chama só de "claude-ads", sem owner.

## Status

[CONFIRMADO] (2026-12-07): https://github.com/AgriciDaniel/claude-ads existe e o owner foi achado por busca. O número "12 plataformas" do Reel é [NÃO VERIFICADO]: não contei as plataformas no README.

## Licença

MIT.

## Estrelas e data

11.492 estrelas em 2026-12-02 (Reel: 11.399). Criado em 2026-02-11.

## Última atividade e release

Último push 2026-12-02. Release `v3.0.0` (2026-12-01).

## Instalação

Instalador multi-host (`install.sh`, `install.ps1`) que escreve em `~/.claude/skills` e `~/.claude/agents`, com venv gerenciado. Existe também a forma de plugin. Instalação testada: **não**. Comandos exatos: README do repo.

## O que lê, escreve, rede e permissões

- Escreve em nível de usuário (`~/.claude/skills`, `~/.claude/agents`). O repo tem um recibo de instalação (`write_install_receipt.py`).
- O que o scanner marcou como `exec` e `base64` foi conferido e é **alarme falso**: `base64.b64decode` decodifica imagem gerada e token (`generate_image.py`, `redaction.py`, `url_utils.py`), há um comentário "no eval()" e um `exec` dentro de um teste.
- Boa prática lida: a skill `ads-setup` registra só a **presença** de segredo e proíbe gravar credencial em arquivo gerado, e há um módulo de redação (`redaction.py`).
- Rede: domínio de geração de imagem (`api.stability.ai`) e do autor. Conexão a contas de anúncio depende de credenciais suas, que não li como são tratadas ponta a ponta.
- Escaneei 80 de 436 arquivos.

## Riscos

- Auditar contas de anúncio envolve dados de cliente e de faturamento: trate como sensível.
- Instalação em nível de usuário. Plugin grande com muitos arquivos de teste e mods.
- Funções que alteram campanhas, se existirem, precisam de aprovação humana: não verifiquei se há escrita em contas.

## Faz o que o Reel promete?

A estrutura é de auditoria multi-plataforma. A contagem de plataformas e a qualidade das auditorias estão **[NÃO VERIFICADO]**.

## Veredito

**instalar isolado.** Em projeto de teste, com dados fictícios, sem conectar contas reais e com a pasta lida antes. Aprovação do usuário para qualquer escrita em `~/.claude`.

## Alternativas

`notfair-plugin` cobre anúncios (Google, Meta, X, LinkedIn, Reddit, TikTok) mas por MCP hospedado. Você já tem os plugins `marketing:*` para campanha e desempenho.

## Fontes

- https://github.com/AgriciDaniel/claude-ads (árvore, scripts, `ads-setup/SKILL.md`, README), 2026-12-07.
- `knowledge/repos/_metadados-2026-12-02.md`.
