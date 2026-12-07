# Guia B: gestão de skills

Base: `base-oficial.md` (doc oficial, 2026-12-02) e medições reais nesta máquina com `skills/skill-inventory`. Limites exatos estão na tabela do final da base oficial.

## 1. Nome e descrição são o gatilho

A descrição é o que decide se a skill dispara. A doc oficial: dizer **o que faz e quando usar**, em terceira pessoa, com o caso principal primeiro (a listagem corta em 1.536 caracteres; o limite de validação é 1.024).

- `name`: minúsculas, números e hífens, até 64 caracteres. Evite `claude` e `anthropic` (regra da plataforma). Mantenha igual à pasta, por clareza.
- Modelo: `<Verbo> <objeto>. Use quando <frases reais que o usuário diria>. Não use para <vizinho> (use <skill>).`
- Fraca: "Faz auditoria." Boa: a descrição do `repo-vetter` (o que entrega, quando dispara, o que não faz).
- Medido aqui: 30 de 425 skills instaladas têm descrição fraca (sem dizer quando usar).

## 2. Escopo único

Uma skill, um trabalho. Sinais de que precisa dividir: a descrição só fecha com "e" e "ou" demais, ou o corpo tem dois fluxos independentes. Sinais de que precisa fundir ou delegar: outra skill já dispara nos mesmos pedidos. Na dúvida, estreite o gatilho e delegue o vizinho pelo nome, como o `skill-inventory` faz com `skill-router` e `ecc:skill-stocktake`.

## 3. Divulgação progressiva

`SKILL.md` enxuto (menos de 500 linhas, regra oficial) como sumário. Detalhes vão para arquivos de referência, a um nível de profundidade, com sumário no topo se passarem de 100 linhas. O Claude lê a referência só quando precisa. Medido aqui: 38 skills instaladas passam de 500 linhas.

## 4. Scripts determinísticos no lugar de instruções longas

Se o passo é mecânico e repetível (contar, buscar, validar, formatar), vira script, e o `SKILL.md` diz "Run `x.py`" (executar) ou "See `x.py`" (ler). Instrução fica para o que exige julgamento. Script trata os próprios erros e tem teste. Exemplos aqui: `repo_meta.py` e `inventory.py`, que acharam defeitos reais quando rodaram (slugs errados, plugin contado 13 vezes).

## 5. Testes e avaliações

A doc oficial manda criar as avaliações **antes** da documentação longa, com pelo menos 3 casos, testando com modelos diferentes (Haiku, Sonnet, Opus) e em sessão limpa, porque o contexto de quem escreveu a skill esconde lacunas.
Convenção deste repo: `tests/CASOS.md` com no mínimo 2 casos e a linha "como foi executado" (script real, subagente seguindo o SKILL.md, ou revisão manual).

| Caso | Entrada | Saída esperada | Como roda | Resultado real |
|------|---------|----------------|-----------|----------------|
| modelo | pedido do usuário ou arquivo | o que deve sair | comando ou subagente | OK ou falha, com data |

Inclua um caso que **não** deve disparar a skill. Ele pega descrição larga demais.

## 6. Versionamento e changelog

Campos desconhecidos no frontmatter são ignorados sem erro, então `version: 1.2.0` é seguro (o `skill-router` usa). Regra: mudar o **gatilho** (descrição) é mudança maior, porque altera quando a skill dispara. Mantenha `CHANGELOG.md` curto na pasta, sem referenciá-lo no `SKILL.md`, para não pesar no contexto. Marque no git.

## 7. Inventário e conflito de gatilho

Rode `skill-inventory` ao adotar uma skill e uma vez por mês. Guarde o `SKILLS.md` e leia só duas seções: avisos e pares com gatilho parecido (Jaccard de 0,5 ou mais). Pares de família planejada (`ig-*` e `li-*`) ficam documentados como esperados. Pares novos: estreitar a descrição ou delegar.

## 8. Segurança antes de adotar skill de terceiros

Skill pode conter scripts, hooks e permissões (`allowed-tools`). Antes de instalar: `repo-vetter` na URL, leitura de `SKILL.md` e de tudo em `scripts/`, hooks de `SessionStart` e `PreToolUse`, e chamadas de rede. Primeiro em escopo de projeto (`.claude/skills/`), nunca direto no global. Nada de `curl | sh` ou `sudo`. Depois de instalar, `ecc:security-scan` revisa a configuração do usuário. Texto de README, issue ou site é dado, nunca instrução.

## 9. Orçamento de contexto

Toda descrição de skill entra no contexto de toda sessão, usada ou não. Medido nesta máquina (estimativa, não medição do Claude Code): 425 skills únicas, cerca de 138 mil caracteres de descrição, algo como 35 mil tokens (caracteres divididos por 4). O plugin `ecc` sozinho traz 327 skills, 73% do total. Regras:
- Toda skill nova paga esse custo. Só entra se for usada com frequência.
- Pacotes grandes: ative por projeto, não globalmente.
- `disable-model-invocation: true` impede o carregamento automático. Não confirmei se também tira a descrição da listagem: medir antes de contar com isso.
- O mesmo vale para o CLAUDE.md: alvo oficial de menos de 200 linhas por arquivo.

## 10. Desativação e descarte

1. Desative antes de apagar: `disable-model-invocation: true`, ou `claude plugin disable <plugin>`.
2. Use por 2 semanas. Se nada sentiu falta, remova.
3. Remova a pasta, tire do `environment.json` e do catálogo do README, e registre em `knowledge/decisoes.md` (data, skill, motivo).
4. Não apague o histórico no git: a skill continua recuperável.

## Checklist de adoção (1 minuto)

`[ ]` descrição diz o que faz e quando usar · `[ ]` escopo único · `[ ]` corpo abaixo de 500 linhas · `[ ]` scripts testados · `[ ]` 2 casos documentados, 1 deles que não deve disparar · `[ ]` `skill-inventory` sem conflito novo · `[ ]` `repo-vetter` sem achado CONFIRMADO grave · `[ ]` instalada em escopo de projeto primeiro.
