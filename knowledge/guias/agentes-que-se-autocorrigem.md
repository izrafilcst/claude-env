# Guia F: agentes que se autocorrigem

Base: CLAUDE.md, tema 8 (carrossel de @simplifyinai, [NÃO VERIFICADO], sem repositório) e tema 7 (dupla conferência do audit da Cloudflare). O exemplo é trading, o padrão serve para qualquer agente que age sozinho: código, dados, atendimento, automação.
**Trading aqui é só paper trading e exemplo de processo. Não é recomendação de investimento.** Os números do carrossel (+$21K, 1.284 trades, Sharpe de 1,4 para 0,9) são ilustrativos de marketing, sem dado auditável.

## O ciclo

`Pesquisar -> Construir -> Tentar matar -> Autópsia -> Corrigir -> Memória -> (volta a Tentar matar)`

| Etapa | No carrossel | Em qualquer agente |
|-------|--------------|--------------------|
| 1. Pesquisar com debate | 4 agentes (preço, fundamentos, macro, cético) | 1 agente cético que tenta derrubar a tese antes de construir |
| 2. Construir | Linguagem natural vira regra em Python, conta paper e backtest | Requisito vira código, ambiente de teste sem efeito real |
| 3. Tentar matar | 30% finais travados, custos dobrados, crises | Casos de teste que o agente nunca viu, custo e erro pioram de propósito, cenários extremos |
| 4. Autópsia | 12 piores perdas, 9 sem stop em gap-down | Agrupar os piores erros por causa comum |
| 5. Corrigir | Stop de 2,5x ATR | Uma correção por causa, não uma por sintoma |
| 6. Memória e controle | Ledger, limites diários, kill-switch, auto-reparo | Registro de cada erro e correção, limites duros, parada de emergência |

## As 7 regras que fazem o ciclo funcionar

1. **Holdout travado.** Separe uma parte dos dados (o carrossel usa 30% finais) e não use para construir nem para ajustar. Só serve para dizer se o agente sobrevive.
2. **Holdout novo depois de cada correção.** A ressalva que o carrossel não faz: se você corrige olhando as piores perdas **dos mesmos dados**, ajusta o agente a elas (overfitting). Depois do fix, valide em dados que ele nunca viu, ou o Sharpe "que melhora" não prova nada.
3. **Custos e atritos piores que o real.** Dobrar custos, atrasos e falhas no teste. Se só sobrevive no cenário otimista, não sobrevive.
4. **Cenários de crise escolhidos de antemão.** Defina as janelas ruins antes de ver o resultado (o carrossel cita 2008 e 2015). Escolher depois é maquiagem.
5. **Autópsia por padrão, não por caso.** Olhe os N piores resultados e procure a causa comum. "9 de 12 sem stop em gap-down" vale mais que 12 consertos individuais.
6. **Dupla conferência antes de agir.** Padrão da skill da Cloudflare no tema 7: o agente varre, depois confere cada achado e marca CONFIRMADO ou ALARME FALSO. Só age no CONFIRMADO. Evita gastar tempo corrigindo alarme falso.
7. **Humano decide o irreversível.** O agente pode se reparar em ambiente de teste. Dinheiro real, envio a clientes, exclusão de dados e deploy exigem aprovação humana.

## Controles de risco (obrigatórios)

- **Limites duros:** perda máxima por dia, tamanho máximo de ação, máximo de iterações e de gasto por rodada.
- **Kill-switch:** uma condição que para tudo sem depender do próprio agente (arquivo de trava, variável, limite externo). Teste o kill-switch.
- **Só volta a operar se o teste passar**, e o teste roda fora do agente.
- **Registro imutável** do que o agente fez, em arquivo que ele só consegue acrescentar.

## Ledger (modelo, arquivo `LEDGER.md` ou CSV)

```
data | ação/trade | resultado | erro observado | causa (autópsia) | correção aplicada | teste que validou | holdout novo? sim/não
```
Regra: nenhuma correção entra sem uma linha no ledger e sem o teste que a validou.

## Especificação do loop (copiar e preencher)

```
Objetivo do agente: ____
Dados de construção: ____   Holdout travado: ____ (quem guarda: ____)
Custos/atritos no teste: ____ vezes o real
Cenários de crise (definidos antes): ____
Limites duros: perda/dia ____ | ação máxima ____ | iterações máximas ____
Kill-switch: ____ (testado em ____)
Quem aprova o irreversível: ____
```

## Quando não usar

- Quando um erro tem custo irreversível e não existe ambiente de teste: sem sandbox, o loop vira risco.
- Quando não há dados novos para o holdout: o agente só vai decorar o que viu.
- Sem tempo para manter o ledger: a memória sem registro é mentira.

## Ligações

Skill `self-correcting-loop` (a construir) gera a especificação acima. Ética de automação: guia D. Antes de usar uma skill ou MCP de terceiros dentro do loop: `repo-vetter`. Para finanças reais ou para oferecer isso a terceiros, há implicações regulatórias: validar com profissional.
