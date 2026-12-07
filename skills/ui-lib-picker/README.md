# ui-lib-picker

Escolhe, entre as 5 bibliotecas de UI verificadas, a mais adequada a um projeto (tipo, uso, stack, público) e gera um prompt pronto para o Claude ou o v0, com checklist de acessibilidade e performance.

- Só texto: sem script. A matriz fica em `references/matriz.md`, dentro da skill, para funcionar fora deste repo.
- Não instala nada e recusa biblioteca cuja licença não cobre o uso (por exemplo Skecher UI em produto de cliente).
- A versão longa é `knowledge/guias/ui-com-cara-de-caro.md` (manter em sincronia).
- Casos de teste e resultados reais: `tests/CASOS.md`
- Instalar: copiar a pasta para `.claude/skills/` do projeto. Instalação global só com aprovação do usuário.
- Vizinhas: `impeccable` e `ecc:make-interfaces-feel-better` (polir), `ecc:frontend-design-direction` (direção visual).
