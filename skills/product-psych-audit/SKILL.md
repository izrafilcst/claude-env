---
name: product-psych-audit
description: Audita uma tela, fluxo, pitch ou descrição de app contra 20 princípios de psicologia de produto (recompensa variável, aversão à perda, ancoragem de preço, FOMO, escassez, prova social e outros) e devolve oportunidades priorizadas, alertas de dark pattern e métrica de guarda. Use quando o usuário pedir revisão de onboarding, paywall, página de preços, retenção ou gamificação, ou perguntar se um mecanismo é manipulativo. Não avalia layout nem acessibilidade (use impeccable ou design:accessibility-review) e não escreve copy persuasiva sem passar pelos testes éticos.
---

# product-psych-audit

Audita o que está na entrada. Não supõe o que não foi mostrado.

## Entrada

Descrição ou captura de uma tela ou fluxo, texto de pitch, ou página pública que o usuário indicar. Se faltar contexto essencial (público, modelo de cobrança, o que o usuário vê antes de pagar), pergunte no máximo 3 coisas antes de auditar.

## Passos

1. Leia `references/principios.md` (os 20 princípios, o sinal de cada um, o risco de dark pattern e o uso ético).
2. Para cada princípio, classifique em um destes estados:
   - **Presente**: a entrada mostra o mecanismo. Cite a **evidência**: a frase, o elemento ou o passo.
   - **Presente com risco**: o mecanismo aparece **e a própria evidência mostra o risco** (número fixo ou falso, prazo que reinicia, preço de referência nunca praticado, saída difícil). Se o risco depende de um dado que falta, marque **Presente** e leve a dúvida para "Decisão pendente".
   - **Ausente**: a entrada descreve a área em que o mecanismo apareceria e ele não está lá, ou declara a ausência.
   - **Não avaliável**: a entrada não cobre a área (por exemplo, o que acontece dentro do app).
   Sem evidência na entrada, nunca "Presente".
3. **Alertas éticos:** todo "Presente com risco" e todo princípio de risco alto que esteja presente vira um alerta, com a correção ética da referência e os 6 testes abaixo.
4. **Oportunidades:** até 5, ordenadas por impacto e esforço. Só mecanismos que também ajudem o usuário. Cada uma com a métrica que mede o efeito e a **métrica de guarda** que mede arrependimento (reembolso, cancelamento logo após cobrança, reclamação).
5. Entregue no formato abaixo.

## 6 testes éticos

1. Transparência: o usuário aprovaria se soubesse o que o mecanismo faz?
2. Verdade: nenhum número, prazo, estoque, nota ou preço de referência é falso ou inflado.
3. Saída: cancelar é tão fácil quanto assinar.
4. Benefício: o mecanismo ajuda o usuário a fazer algo que ele já quer.
5. Vulneráveis: menores, apostas e saúde mental pedem regra mais dura, ou o princípio não entra.
6. Guarda: se o arrependimento sobe junto com a conversão, desfaça.

## Formato da saída

```
# Auditoria: <nome da tela ou fluxo>  (data)
Entrada avaliada: <o que foi visto> | Não avaliável por falta de dado: <lista>
Princípios presentes: | # | princípio | estado | evidência |
Alertas éticos: | # | princípio | por que é risco | correção |
Oportunidades (máx. 5): | ação | princípio | métrica | métrica de guarda |
Decisão pendente para o usuário: <o que só ele pode decidir>
```

## Limites

- A lista de 20 princípios vem de um Reel ([NÃO VERIFICADO]), não de pesquisa. É vocabulário de trabalho, não prova de efeito.
- Auditoria não substitui teste A/B nem pesquisa com usuários.
- Leis (CDC, LGPD) e regras de loja: indicar o ponto de atenção e mandar validar com profissional. Não dar parecer.
- Se o pedido for maximizar conversão com tática marcada como risco alto, recuse a tática e proponha a alternativa honesta da referência.
- Testes e resultados: `tests/CASOS.md`.
