# ai-marketing-skills

Consulta em 2026-12-07 (números do GitHub: 2026-12-02, de `_metadados-2026-12-02.md`). Método: `repo_meta.py` e `scan_repo.py` do `repo-vetter`, mais leitura pontual via `gh api`. Nada clonado, instalado ou executado.

## Resumo

Coleção de skills de marketing e vendas do Eric Siu (Single Grain): SEO e AEO, outbound, enriquecimento de leads, produção de conteúdo, finanças e outras. O Reel destaca o "Outbound Engine": outbound a partir do perfil de cliente ideal.

## Status

[CONFIRMADO] (2026-12-07): https://github.com/ericosiu/ai-marketing-skills existe. O Reel citava `ericosu` (letra a menos): o owner real é `ericosiu`.

## Licença

MIT.

## Estrelas e data

3.908 estrelas em 2026-12-02 (Reel: 3.888). Criado em 2026-03-28.

## Última atividade e release

Último push 2026-12-01. Sem release publicada.

## Instalação

O README manda `npx skills add ericosiu/ai-marketing-skills` (Node 22.20 ou mais novo), com opções para vários agentes ou uma skill só. Isso **executa um CLI de terceiros baixado do npm**: não rodei e não recomendo sem ler. O README traz também a cópia manual (`mkdir -p .claude/skills && cp -R ai-marketing-skills/<skill> .claude/skills/`), que é a forma preferível. Instalação testada: **não**.

## O que lê, escreve, rede e permissões

- A cópia manual escreve só em `.claude/skills/` do projeto.
- Os scripts Python (scan de 80 de 442 arquivos) chamam APIs de fornecedores com as **suas** chaves por variável de ambiente (por exemplo `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`): Anthropic, Gemini, Instantly e Apollo. Há `subprocess` (31) e cliente HTTP (26), esperados em skills de automação.
- O domínio `gateway.singlebrain.com` aparece 129 vezes, e eu li o contexto: são **links de venda** ("Connect the Single Brain Gateway" para rodar nas suas contas ao vivo), não chamadas feitas pelos scripts. As skills são declaradas gratuitas e MIT. O README também oferece um serviço gerenciado (Single Grain e Single Brain).
- Existe `security/sanitizer.py` no repo, um sanitizador que não li.

## Riscos

- O Gateway da Single Brain é um intermediário comercial entre suas contas e a ferramenta: não conectar sem ler termos.
- O Outbound Engine envia e-mail frio: consentimento, LGPD e regras de envio entram em jogo (ponto para profissional, não parecer).
- `npx` de terceiros e muitas chaves de API em variáveis de ambiente.

## Faz o que o Reel promete?

O README descreve o fluxo "do perfil de cliente ideal ao e-mail enviado". **Não testado.** Resultado de vendas é afirmação de marketing.

## Veredito

**instalar isolado**, por cópia manual de **uma skill por vez** no escopo de projeto, **sem** `npx skills add` e **sem** o Gateway. Para outbound, só em modo de teste, sem envio real, até haver revisão de consentimento e de conformidade.

## Alternativas

`marketingskills` (coreyhaines31) cobre copy e cold email com texto puro. O plugin `sales:draft-outreach` já está instalado.

## Fontes

- https://github.com/ericosiu/ai-marketing-skills (README, `outbound-engine/README.md`, `outbound-engine/SKILL.md`, árvore), 2026-12-07.
- `knowledge/repos/_metadados-2026-12-02.md`.
