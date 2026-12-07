# self-correcting-loop

Projeta o ciclo de autocorreção de um agente que age sozinho: holdout travado, custos piores que o real, autópsia dos piores erros, ledger, limites duros e kill-switch.

- Só texto: sem script. O modelo de ledger fica em `references/ledger.md`, dentro da skill.
- Não opera dinheiro real nem ação irreversível. Trading só como paper e exemplo de processo. Não é recomendação de investimento.
- Guia de apoio no repo da base: `knowledge/guias/agentes-que-se-autocorrigem.md`.
- Casos de teste e resultados reais: `tests/CASOS.md`
- Instalar: copiar a pasta para `.claude/skills/` do projeto. Instalação global só com aprovação do usuário.
- Revisão de falhas de um loop existente: `ecc:loop-design-check`.
