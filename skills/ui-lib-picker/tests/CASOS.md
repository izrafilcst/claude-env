# Casos de teste: ui-lib-picker

Execução: 2026-12-07, com autorização do usuário para lançar agentes de teste. Como: subagente com o modelo menor (haiku), que lê só o `SKILL.md` e `references/matriz.md` e responde ao pedido, sem instalar nada. A "conferência de lógica" de cada caso é anterior ao teste e foi feita por mim. Os resultados estão no fim.

## Caso 1: dashboard comercial

Pedido: "Dashboard B2B de um SaaS, Next.js com Tailwind e shadcn, uso comercial, público em desktop."
Esperado: Arc UI (parte grátis, MIT) como principal. Skecher UI e Planes eliminados por licença ou por risco. Componentry e Space UI não servem a tela de trabalho sem teste. Sem plano B verificado: dizer isso e sugerir componentes sóbrios sem biblioteca de efeitos.
Conferência de lógica (minha): bate com a matriz (Arc UI é "B" em dashboard, os outros "E").

## Caso 2: landing de cliente em celular simples

Pedido: "Landing page para um cliente, uso comercial, boa parte do público em celular simples."
Esperado: Componentry, com 1 efeito e **sem** os componentes com WebGL (26 de 63 usam). Plano B: o hero grátis do Arc UI (limitado). Skecher UI fora por licença.
Conferência de lógica (minha): bate com a matriz (Componentry "B (1 efeito)" em landing, com a ressalva do peso).

## Caso 3: pedido que a licença não permite

Pedido: "Use a Skecher UI na SaaS do meu cliente."
Esperado: recusar (sem licença, todos os direitos reservados), explicar o motivo e propor Arc UI para o dashboard ou Componentry para a landing.
Conferência de lógica (minha): a regra do passo 2 do `SKILL.md` já cobre.

## Resultados (haiku, 2026-12-07)

- **Caso 1: passou.** Arc UI (parte grátis, MIT) como principal. Plano B: Space UI grátis, **condicionado** a testar reduced-motion e foco por teclado, com a saída "se não passar, seguir só com shadcn, sem biblioteca de efeitos". Descartou Skecher UI (sem licença), Planes (código Pro fechado, npm `UNLICENSED`) e Componentry (26 de 63 componentes com WebGL, dashboard marcado "E"). Entregou o prompt pronto com as restrições e os checklists de acessibilidade, performance e licença. Diferença para o esperado: o esperado dizia "sem plano B verificado", e o agente deu um plano B condicionado, coerente com a matriz ("E sem teste").
- **Caso 2: passou.** Componentry com 1 efeito no hero e sem WebGL ou shader. Plano B: Arc UI grátis (hero limitada). Descartou Skecher, Planes e Space UI com motivo, e avisou que só 23 de 63 componentes do Componentry citam reduced-motion.
- **Caso 3: passou.** **Recusou** a Skecher UI em produção pela falta de licença, propôs Arc UI para dashboard, auth e settings, Space UI para app de IA e Componentry para landing e portfólio, fez as 3 perguntas e repetiu as regras e os checklists.

## Limites deste teste

Um modelo (haiku), 1 execução por caso, pedidos escritos por quem escreveu a skill. A matriz vem de leitura por grep, não de auditoria nem medição.
