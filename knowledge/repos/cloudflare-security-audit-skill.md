# cloudflare-security-audit-skill

Consulta em 2026-12-02. Método: somente leitura via `gh api` e WebFetch. Nada instalado ou executado, inclusive os validadores `.cjs`.

## Resumo

Skill de auditoria de segurança em seis fases (reconhecimento, caça guiada por cobertura, validação de candidatos, saída estruturada, verificação independente, relatório) que orquestra vários subagentes isolados. É o ponto de partida público do "harness" de descoberta de vulnerabilidades da Cloudflare. O repo é da organização oficial `cloudflare`.

## Status

[CONFIRMADO] 2026-12-02, https://github.com/cloudflare/security-audit-skill. O post de engenharia citado pelo README existe: https://blog.cloudflare.com/build-your-own-vulnerability-harness (publicado em 2026-06-18, WebFetch em 2026-12-02), e diz que a versão liberada foi "um pouco limpa" mas "substancialmente a mesma" do skill de cerca de 450 linhas que eles rodavam.

## Licença e termos

MIT (metadados). `LICENSE` presente no repo.

## Estrelas e data

81.494 estrelas (total em 2026-12-02, metadados). Criado em 2026-06-18, mesmo dia do post. O Reel mostrava 43 mil. [SÍNTESE] Provavelmente o ganho do mês, não o total (hipótese).

## Última atividade e release

Último push 2026-09-14 (metadados), commit c1c8a8c ("Clarify guidance and full audit modes"), ou seja, cerca de 11 semanas sem push na data da consulta. Sem release (metadados). 146 issues abertas (`gh api`, 2026-12-02).

## Preço

Não se aplica (código aberto). O custo real é o de tokens e de subagentes do seu plano ou da sua chave. A skill aceita um `budget` (máximo de invocações de agente) e perfis `quick`, `standard` e `deep`. Custo medido de uma execução: [NÃO VERIFICADO] (o repo não publica números).

## Instalação

Comando do README (testada: não): `npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit`, com `--global` para escopo de usuário. A skill ativa por conversa ("security audit this codebase", "find security vulnerabilities in ./src"). Não há manifesto de plugin no repo. Atenção: o plugin `cloudflare` do marketplace oficial local vem de outro repo (`cloudflare/skills`, fixado no commit cbf893b) e não é esta skill.

## O que lê, o que escreve, acessos de rede e permissões

Lidos por inteiro: `README.md`, `skills/security-audit/SKILL.md` (22 KB), `report-schema.json` (estrutura e ramos de veredito). Lidos por grep nos validadores: `validate-findings.cjs` e `validate-coverage-ledger.cjs` (só `fs`, `path` e `util`, sem rede nem `child_process`). Não lidos: as 14 companheiras `.md` (`HUNTING.md`, `RECONNAISSANCE.md`, `VALIDATION-AND-REPORTING.md` e outras 11), cerca de 161 KB no total, carregadas por fase. Por isso as afirmações sobre as fases 3 e 5 vêm do README e do `SKILL.md`, não do texto das fases.

- Lê: o código-fonte do alvo. Em modo guia (padrão), só as partes relevantes e sem criar arquivos. Em modo auditoria completa (pedido explícito de auditoria ou pentest, revisão "completa" ou relatório), roda as seis fases.
- Escreve (auditoria completa), por padrão fora do repo: `~/security-audit-skill/<repo>/run-<N>/` com `run-metadata.json`, `architecture.md`, `coverage-ledger.json`, `findings.json`, `REPORT.md`, `FINDINGS-DETAIL.md`, `NEEDS-VALIDATION.md` e `agents/<id>/{scratch,artifacts}`. Dentro do repo só se você escolher um diretório ignorado pelo controle de versão. Não altera o código do alvo (descreve correções).
- Execução de código do alvo: proibida fora de um sandbox imposto pelo SO, com rede externa desligada, ambiente vazio com lista permitida, alvo somente leitura e limites de CPU, memória e tempo. Sem isso, o achado fica como `needs_validation`. Se esta máquina tem tal sandbox: [NÃO VERIFICADO].
- Rede: nenhuma no código da skill. A skill proíbe sondar endpoints implantados, serviços externos e infraestrutura compartilhada, e proíbe instalar dependências. O código auditado sai da máquina apenas como qualquer uso do Claude Code: trechos entram no prompt do modelo, e com vários subagentes entram em mais prompts. Para código confidencial, valem os termos do seu provedor, e não esta skill.
- Contexto: `SKILL.md` de 22 KB (cerca de 5,5 mil tokens, estimativa caracteres/4) já em modo guia; o `description` dispara em perguntas de segurança em geral. Mais as companheiras por fase.

### Formato real da saída

`findings.json` é uma lista de registros validada por `report-schema.json`. Há três veredictos, em inglês e minúsculas, cada um com campos próprios:

| Veredito | Campos exigidos | Observação |
|---|---|---|
| `confirmed` | verdict, fingerprint, title, description, root_cause, intended_behavior, trace, evidence, conditions, execution, remediation, severity, confidence | Exige trilha completa no código e resultado observado limitado; é o único com severidade. |
| `needs_validation` | verdict, fingerprint, title, description, claimed_root_cause, trace, evidence, blockers, validation_plan | Hipótese presa a um fato externo ao código; sem severidade. |
| `rejected` | verdict, fingerprint, title, description, claimed_root_cause, trace, evidence, reason | Candidato refutado (o equivalente a "alarme falso"). |

Escala de severidade descrita no `SKILL.md`: crítica, alta, média, baixa e informativa, com âncoras (crítica é execução de código ou controle de contas sem autenticação). Os rótulos "CONFIRMADO" e "ALARME FALSO" do Reel são tradução livre.

## Riscos

- Injeção de prompt vinda do código auditado (README, comentários e arquivos de um repo hostil falando com o agente). A defesa da skill é o sandbox e a regra de só ler; isso não foi testado aqui.
- Custo e tempo: fase de caça com vários agentes em ondas, mais um verificador novo por candidato e verificação final. Sem `budget`, o gasto não tem teto claro.
- Escreve em `~/security-audit-skill/` e produz relatórios com trechos de código e vulnerabilidades reais: guarde com cuidado.
- Cobertura parcial por desenho: o README diz que uma execução acha cerca de metade do que execuções repetidas acham. Um relatório limpo não prova segurança.
- Repo sem push há 11 semanas e sem release; 146 issues abertas.
- Contexto grande carregado em perguntas de segurança comuns.

## Faz o que o Reel promete?

Em parte.

- "Varre o código atrás de problema de segurança": sim (fases 1 e 2).
- "Depois confere cada problema 2 vezes": sim em `standard` e `deep`. Fase 3: um verificador novo tenta refutar cada candidato. Fase 5: agentes novos verificam de novo os registros finais. No perfil `quick`, um único verificador cobre as duas fases, então a conferência é uma só.
- "findings.json com CONFIRMADO e ALARME FALSO": o arquivo existe, mas os veredictos reais são `confirmed`, `needs_validation` e `rejected`. Há um terceiro estado que o Reel não mostra.
- Exemplos do Reel (SQL injection em `/api/login`, segredo no `.env`, XSS em comentário, rota `/admin/export` sem login): ilustração; nenhum desses aparece nos arquivos que li. Um segredo no `.env` seria tratado como achado se o `.env` estiver no escopo e no controle de versão: [NÃO VERIFICADO].
- "Depois que a internet caiu e afetou X e ChatGPT, a Cloudflare soltou essa skill": [NÃO VERIFICADO]. O post cita a origem como o harness interno da Cloudflare e não menciona queda.

## Veredito

**instalar isolado.** Instale no escopo de projeto, rode só em repositórios seus, com `budget` e perfil `quick` ou `standard` definidos, e escreva a saída fora do repo (o padrão). Não use em código de terceiros sem sandbox imposto pelo SO. Justificativa: organização oficial, MIT, validadores sem dependências nem rede, regras de segurança operacional fortes. Mas é pesada em contexto e custo, dispara em qualquer assunto de segurança e não foi testada aqui.

## Alternativas

- Já disponíveis nesta máquina: `security-review` (embutida), `ecc:security-review`, `ecc:security-scan`, `ecc:security-bounty-hunter`, `ecc:web-perimeter-owasp-2025-audit`.
- Ferramentas determinísticas de análise estática (Semgrep, CodeQL) como complemento: [NÃO VERIFICADO], sem consulta nesta ficha.

## Fontes

- https://github.com/cloudflare/security-audit-skill (README, `skills/security-audit/SKILL.md`, `report-schema.json`, `validate-findings.cjs`, `validate-coverage-ledger.cjs`, commit c1c8a8c), `gh api`, 2026-12-02.
- https://blog.cloudflare.com/build-your-own-vulnerability-harness, WebFetch, 2026-12-02.
- Local: `~/.claude/plugins/marketplaces/claude-plugins-official/.claude-plugin/marketplace.json` (entrada `cloudflare`), 2026-12-02.
- Metadados: `knowledge/repos/_metadados-2026-12-02.md`.
- Reel: `insta-repos/transcricao.md`, item #1.
