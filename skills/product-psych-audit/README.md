# product-psych-audit

Audita uma tela, fluxo ou descrição de app contra 20 princípios de psicologia de produto e devolve oportunidades, alertas de dark pattern e métrica de guarda.

- Só texto: não tem script. A lista dos princípios fica em `references/principios.md`, dentro da skill, para ela funcionar fora deste repo.
- A versão longa, com métricas, é `knowledge/guias/psicologia-de-produto-aplicada.md` (manter em sincronia).
- Regra central: sem evidência na entrada, o princípio é "Não avaliável", nunca "Presente".
- Casos de teste e resultados reais: `tests/CASOS.md`
- Instalar: copiar a pasta para `.claude/skills/` do projeto. Instalação global só com aprovação do usuário.
- Não cobre layout nem acessibilidade (`impeccable`, `design:accessibility-review`). Leis: validar com profissional.
