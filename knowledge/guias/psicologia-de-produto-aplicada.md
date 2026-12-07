# Guia D: psicologia de produto aplicada (checklist de auditoria)

Base: CLAUDE.md, tema "Psicologia de produto: 20 princípios" (Reel de @charles.unemployed, [NÃO VERIFICADO], lista curta sem pesquisa por trás). Tratar como vocabulário de trabalho, não como ciência provada. Datas e leis: validar com profissional.

## Como auditar

Para cada princípio, marque **Ausente**, **Presente** ou **Presente com risco** na tela, no fluxo ou na descrição do app. Depois: registre o mecanismo, o benefício ao usuário e como ele sai sem atrito. Princípio marcado "alto" na coluna de risco exige a regra ética da coluna "Uso ético".

| # | Princípio | Sinal de que está presente | Como aplicar | Métrica | Risco de dark pattern | Uso ético |
|---|-----------|----------------------------|--------------|---------|-----------------------|-----------|
| 1 | Variable reward | Prêmio varia (baú, drop, feed) | Variar dentro de uma faixa conhecida | Retorno D7, sessões por semana | Alto: vira caça-níquel | Mostrar chances, nunca com dinheiro ou menores |
| 2 | Loss aversion | Streak, "você vai perder" | Avisar só perda real, oferecer pausa | Retenção D30, saída após streak quebrada | Alto: streak usado para culpar | Permitir congelar o streak |
| 3 | Price anchoring | Preço riscado, plano caro ao lado | Referência que já foi praticada de verdade | Conversão do plano, ticket médio | Alto: preço de referência inflado | Guardar o histórico do preço antigo |
| 4 | Reciprocity | Brinde antes do pedido | Dar valor real sem exigir cadastro | Conversão pós-brinde | Médio: brinde que cobra dados | Brinde sem condição escondida |
| 5 | FOMO | Prazo, contagem regressiva | Só prazo que existe (evento, lote) | Conversão no prazo, devoluções | Alto: contagem falsa | Prazo igual para todos e verificável |
| 6 | IKEA effect | Usuário monta ou personaliza | Deixar configurar o que importa | Conclusão da configuração, retenção | Baixo | Permitir exportar o que ele criou |
| 7 | Decoy effect | 3 planos, o do meio "óbvio" | Opção intermediária honesta | Mix de planos | Médio: isca enganosa | A opção "pior" precisa ser realmente pior, não sabotada |
| 8 | Commitment and consistency | "Prometa 10 min por dia" | Meta pequena que ele escolhe e muda | Cumprimento da meta | Médio | Meta editável, sem cobrança moral |
| 9 | Sunk cost | "Você já investiu X" | Mostrar progresso real | Cancelamentos, tempo até cancelar | Alto: reter por culpa | Não usar para impedir a saída |
| 10 | Endowed progress | Barra já começa em 2 de 10 | Começo real (algo já feito) | Conclusão do onboarding | Médio: progresso falso | Só contar passos verdadeiros |
| 11 | Curiosity gap | Conteúdo borrado, teaser | Revelar após ação simples | CTR do teaser, satisfação depois | Alto: clickbait, esconder o essencial | O teaser entrega o que promete |
| 12 | Framing effect | Preço por dia em vez de ano | Mostrar o total junto | Conversão, reclamações de cobrança | Alto: esconder o total anual | Total, periodicidade e renovação visíveis |
| 13 | Loading the trigger | "Lembre-me amanhã" | Lembrete que o usuário agenda | Opt-in e opt-out de notificações | Médio: spam | Frequência escolhida por ele, desligar em 1 toque |
| 14 | Fresh start effect | Reengajar na segunda ou no mês novo | Convidar em marcos naturais | Reativação | Baixo | Sem pressão se ele ignorar |
| 15 | Tamagotchi effect | Mascote que "precisa" de cuidado | Cuidado como jogo, sem punir ausência | Retorno, queixas de ansiedade | Alto: culpa e punição | Mascote nunca "morre" por ausência |
| 16 | Scarcity | "Restam 3" | Só estoque ou vaga real | Conversão, devoluções | Alto: escassez falsa | Número vem do estoque de verdade |
| 17 | Status | Ranking, ligas | Premiar o hábito saudável | Engajamento por semana | Médio: competição tóxica | Permitir sair do ranking |
| 18 | Social proof | Nota 4,8, "1.200 usaram" | Só dado real e verificável | Conversão | Alto: avaliação ou número falso | Mostrar de onde vem o número |
| 19 | Social currency | "Você está no top 2%" | Resultado real, fácil de compartilhar | Compartilhamentos por usuário | Médio: expõe dados | Compartilhar só com consentimento |
| 20 | Identity-based habits | "Você é um Runner" | Reforçar identidade que ele escolheu | Retenção D30 | Médio: rotular | Ele escolhe e pode mudar o rótulo |

Agrupamento (do CLAUDE.md): retenção e hábito (1, 2, 13, 14, 15, 20), preço e conversão (3, 4, 5, 7, 12, 16), investimento e progresso (6, 8, 9, 10, 11), social e status (17, 18, 19).

## Uso ético: 6 testes antes de aplicar

1. **Transparência:** o usuário aprovaria se soubesse exatamente o que o mecanismo faz?
2. **Verdade:** nenhum número, prazo, estoque ou nota é falso ou inflado.
3. **Saída:** cancelar ou sair é tão fácil quanto entrar. Se assinar é 1 toque, cancelar é 1 toque.
4. **Benefício:** o mecanismo ajuda o usuário a fazer o que ele já quer? Anote o benefício em uma linha.
5. **Vulneráveis:** menores, apostas e saúde mental pedem regra mais dura, ou o princípio não entra.
6. **Métrica de guarda:** meça arrependimento junto com conversão: reembolsos, cancelamento logo após a cobrança, reclamações. Se subir, desfaça a mudança.

Brasil (consulta a profissional, não é parecer): publicidade e preço no CDC, e uso de dados para personalizar na LGPD.

## Ficha de auditoria (copiar e preencher)

```
Tela ou fluxo: ____   Data: ____
Princípio | Ausente/Presente/Com risco | Evidência (o que se vê) | Oportunidade ou alerta | Métrica de guarda
...
Alertas éticos: ____   Decisão: manter / ajustar / remover   Registrar em knowledge/decisoes.md
```

Exemplo preenchido: tela de planos com contador "oferta acaba em 02:00" que reinicia ao recarregar. Princípio 5 (FOMO): **Presente com risco**, contagem falsa. Alerta: remover ou ligar a um prazo real. Métrica de guarda: reembolsos em 7 dias.

Relação com outros guias: o guia E (UI) trata efeito visual como tempero, a mesma lógica vale aqui: poucos mecanismos, escolhidos, e nunca contra o interesse do usuário.
