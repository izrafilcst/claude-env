---
name: skill-inventory
description: Audita as skills instaladas (usuário, projeto e plugins) e gera SKILLS.md com nome, origem, tamanho, data, avisos de limite da doc oficial, descrições fracas e pares de skills com gatilhos parecidos. Use quando o usuário pedir inventário, auditoria ou limpeza de skills, quiser saber se uma skill nova colide com as existentes, ou antes de adotar skill de terceiros. Não roteia pedidos (use skill-router) nem avalia a qualidade do conteúdo (use ecc:skill-stocktake).
---

# skill-inventory

Relatório determinístico das skills. Só lê arquivos locais, não executa nenhuma skill nem script delas e não usa rede.

## Quando usar

- "Quais skills eu tenho?", "limpe minhas skills", "essa skill nova conflita com alguma?".
- Antes de adotar skill de terceiros: veja se o gatilho dela colide com o que já existe.
- Rotina mensal: SKILLS.md atualizado mostra o que cresceu, ficou velho ou ficou fraco.

## Quando não usar

- Para escolher qual skill atende um pedido: use `skill-router`.
- Para julgar se o conteúdo de uma skill é bom ou redundante: use `ecc:skill-stocktake`. Este inventário só mede.

## Como rodar

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/inventory.py --out SKILLS.md
python3 ${CLAUDE_SKILL_DIR}/scripts/inventory.py --root skills --out SKILLS.md   # inclui as skills de um repo
```

Varre `.claude/skills` do projeto, `~/.claude/skills` e os plugins listados em `installed_plugins.json`, sem repetir versões do cache. `--claude-dir` e `--project` mudam as origens. Os limites vêm de `knowledge/guias/base-oficial.md`.

## Como ler o relatório

| Aviso | Significa | O que fazer |
|-------|-----------|-------------|
| `descricao-fraca` | Menos de 40 caracteres ou sem indicar quando usar | Reescrever: o que faz e quando usar |
| `corpo>=500-linhas` | Passa do limite recomendado | Mover detalhes para arquivos de referência |
| `descricao>1024`, `name-invalido`, `tags-xml` | Quebra a regra da doc da plataforma | Corrigir antes de publicar |
| `palavra-reservada` | `claude` ou `anthropic` no nome. Regra da plataforma, não do Claude Code: há skills oficiais com `claude` no nome | Só importa se for publicar pela API |
| `name-difere-da-pasta` | Informativo: a doc não exige igualdade | Ignorar, ou alinhar por clareza |
| `frontmatter-ausente` | Sem `---` na primeira linha | Corrigir |

Seção de conflitos: pares com descrições de vocabulário parecido (Jaccard de 0,5 ou mais). É heurística de palavras, não de significado. Famílias planejadas (`ig-*` e `li-*`, `golang-patterns` e `kotlin-patterns`) aparecem de propósito: decida caso a caso.

## Checar uma skill nova antes de adotar

1. Coloque a skill em uma pasta própria e rode com `--root <pasta>`.
2. Procure o nome dela em "Conflitos de gatilho".
3. Se aparecer, estreite a descrição ao seu escopo único, ou delegue para a skill existente dizendo isso no texto.

## Limites conhecidos

- O mesmo plugin pode aparecer duas ou mais vezes em "duplicados" quando há versões diferentes registradas.
- A medida de conflito não entende semântica: duas descrições com palavras diferentes sobre o mesmo assunto não são pegas.
- Testes e resultados reais: `tests/CASOS.md`.
