# Ledger do loop (modelo)

Arquivo de acréscimo: o agente só acrescenta linhas, nunca edita as antigas. Guarde fora da pasta que o agente consegue reescrever.

```
data | rodada | ação ou resultado | erro observado | causa (da autópsia) | correção aplicada | teste que validou | holdout novo? sim/não | status (CONFIRMADO | ALARME FALSO)
```

Regras de uso:
- Uma linha por correção. Sem linha e sem teste, a correção não entra.
- "Holdout novo?" precisa ser **sim** para a correção contar como validada. Se for não, a linha fica como hipótese.
- ALARME FALSO também é registrado, para o agente não perseguir o mesmo alarme de novo.
- Antes de cada rodada, o agente lê o ledger inteiro para não repetir erro nem desfazer correção.

Exemplo de preenchimento (fictício):

```
2026-12-02 | 3 | 12 piores casos da rodada | 9 de 12 sem verificação de limite | falta de limite em entrada extrema | limite máximo por ação | teste novo com entradas extremas | sim | CONFIRMADO
2026-12-02 | 3 | alerta de entrada vazia | tratamento ausente | entrada vazia já era barrada antes | nenhuma | releitura do trecho | n/a | ALARME FALSO
```
