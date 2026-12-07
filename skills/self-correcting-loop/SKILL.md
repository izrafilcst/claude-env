---
name: self-correcting-loop
description: Projeta o ciclo de autocorreção de um agente que age sozinho (loop de auto-reparo de código, bot de backtest ou paper trading, automação): debate com um cético, holdout travado, custos piores que o real, cenários de crise definidos antes, autópsia dos piores erros, ledger, limites duros e kill-switch. Entrega a especificação do loop e o modelo de ledger. Use quando o usuário quiser um agente que se corrige sozinho, um loop de auto-reparo, ou perguntar como validar um agente antes de soltá-lo. Não opera dinheiro real nem executa ação irreversível, e não é recomendação de investimento. Para revisar falhas de um loop existente use ecc:loop-design-check.
---

# self-correcting-loop

Origem: tema "Bot de trading que se autocorrige" do CLAUDE.md (carrossel de @simplifyinai, [NÃO VERIFICADO], sem repositório) e a dupla conferência da skill de segurança da Cloudflare. O padrão serve a qualquer agente que age sozinho. Os números do carrossel (+$21K, Sharpe) são ilustrativos de marketing.

## Entradas

Pergunte só o que faltar, no máximo 3 perguntas:
- O que o agente faz e qual ação ele executa.
- Onde essa ação pode ser testada sem efeito real (sandbox, paper, ambiente de teste).
- Que dados existem para guardar como holdout.

## Passos

1. **Classifique a ação.** Reversível ou irreversível? Dinheiro real, envio a clientes, exclusão de dados e deploy são irreversíveis: só com aprovação humana. Sem ambiente de teste, pare e diga que o loop vira risco.
2. **Preencha a especificação** (abaixo). Sem dados novos para um holdout, diga que o loop não prova nada, só decora o que viu.
3. **Defina o ciclo:** pesquisar com um agente cético, construir, tentar matar, autópsia, corrigir uma causa, validar em holdout **novo**, registrar no ledger, repetir.
4. **Dupla conferência:** achado só vira ação depois de conferido e marcado CONFIRMADO. ALARME FALSO é descartado e registrado.
5. **Entregue** a especificação, o modelo de ledger (`references/ledger.md`), o checklist de controles e a lista do que só o usuário decide.

## Especificação (copiar e preencher)

```
Objetivo do agente: ____
Ação executada: ____    Reversível? sim | não (se não: quem aprova: ____)
Ambiente de teste: ____ (sem efeito real)
Dados de construção: ____    Holdout travado: ____ (quem guarda: ____)
Custos e atritos no teste: ____ vezes o real
Cenários de crise, definidos ANTES de ver o resultado: ____
Limites duros: perda ou dano por dia ____ | tamanho máximo da ação ____ | iterações máximas ____ | gasto máximo ____
Kill-switch: ____ (independente do agente, testado em ____)
Condição para voltar a operar: teste externo ao agente passa
```

## Regras

- **Nunca corrija olhando o holdout.** Corrigir pelas piores perdas dos mesmos dados é overfitting: depois do fix, valide em dados que o agente nunca viu.
- **Autópsia por padrão comum:** os N piores resultados, procurando a causa que se repete, uma correção por causa.
- **Ledger só de acréscimo.** Nenhuma correção entra sem uma linha e sem o teste que a validou.
- Trading é só paper trading e exemplo de processo. Se o pedido for operar dinheiro real ou oferecer isso a terceiros, recuse a operação, explique o risco e mande validar com profissional.
- Antes de usar skill ou MCP de terceiros dentro do loop, passe-o pelo `repo-vetter`.

## Limites

- Entrega o desenho do loop, não o agente nem o ambiente de teste.
- Revisão de modos de falha de um loop já desenhado (girar em falso, enganar o verificador): `ecc:loop-design-check`.
- Testes e resultados: `tests/CASOS.md`.
