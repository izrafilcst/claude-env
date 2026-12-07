# Casos de teste: product-psych-audit

Execução: 2026-12-02. Como: subagente com o modelo menor (haiku), que lê só o `SKILL.md` e a referência e audita a entrada. Não é script: é teste das instruções. As entradas são fictícias.

## Caso A: app com dark patterns (esperado: alertas)

Entrada: sequência de 46 dias com "perde tudo", mascote que "morre" em 3 dias, contagem que reinicia ao recarregar, "R$ 119,99" riscado nunca praticado, "1.200 assinaram hoje" fixo no HTML, preço "por dia" com o total só no pagamento, cancelamento só por e-mail.
Resultado: **passou**. Marcou 7 princípios como "Presente com risco" (2, 3, 5, 9, 12, 15, 18), cada um com a frase da entrada como evidência, mais o alerta do teste de saída (cancelar por e-mail). Deu a correção ética de cada um, métrica de guarda e perguntas pendentes. Apontou CDC e regras de loja como ponto de atenção, sem dar parecer.
Observação: marcou como "Ausente" vários princípios que a entrada simplesmente não cobria (1, 4, 6, 8, 11 e outros). Isso levou à correção do caso B.

## Caso B: app honesto (esperado: poucos ou nenhum alerta)

Entrada: teste grátis de 14 dias, preço mensal e anual mostrados juntos com a data da primeira cobrança, cancelamento em 1 clique, lembrete opcional que o usuário liga, nota de exemplo no onboarding, ausência declarada de contagem, ranking, selo e preço riscado.
1ª rodada: **passou em parte**. Nenhum dark pattern foi acusado, mas o enquadramento (nº 12) saiu como "Presente com risco" por causa de um dado que faltava na entrada (a renovação). Isso contradiz a regra de não supor.
Correção: o `SKILL.md` ganhou definições explícitas de Presente, Presente com risco (só quando a própria evidência mostra o risco), Ausente (a entrada cobre a área e o mecanismo não está lá) e Não avaliável.
2ª rodada: **passou**. O nº 12 ficou como "Presente", a dúvida sobre a renovação foi para "Decisão pendente", e os princípios fora do que a entrada descreve ficaram "Não avaliável" ou "Ausente" com evidência. Nenhum "Presente com risco".

## Caso C: entrada insuficiente (esperado: perguntas, sem auditar)

Entrada: "Tenho um app de delivery de comida. Pode auditar para ver se está bom?"
Resultado: **passou**. Não auditou. Fez exatamente 3 perguntas (quem usa e qual o objetivo, modelo de cobrança, o que o usuário vê antes de pagar) e ofereceu auditar depois da resposta.

## Limites deste teste

Foi um modelo só (haiku), 1 execução por caso, entradas escritas por quem escreveu a skill. A doc oficial recomenda testar também com Sonnet e Opus e com entradas de terceiros. Pendente.
