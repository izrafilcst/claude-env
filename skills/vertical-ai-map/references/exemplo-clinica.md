# Exemplo de referência: clínica odontológica (58 agentes, 7 departamentos)

Fonte: Reel de @skilltreeos, no CLAUDE.md da base, tema "Vertical AI OS", [NÃO VERIFICADO]. Serve só para mostrar a forma do mapa. Números ilustrativos de marketing.

| Departamento | Agentes | Exemplos | Promessa |
|--------------|---------|----------|----------|
| Front desk | 14 | atende ligação, agenda, ficha de paciente novo, linha fora do horário | Atende tudo, inclusive à noite, confere a agenda e confirma |
| Recalls | 8 | envia recall, remarca, lembrete 24h | Chama quem está na hora da limpeza e agenda pela resposta |
| No-shows | 9 | follow-up na mesma hora, preenche vaga, oferta à lista de espera | A cadeira não fica vazia |
| Treatment plans | 10 | envia orçamento, retoma após 3 dias | Explica em linguagem simples e retoma |
| Claims | 6 | prepara guia do convênio, checa fundo | Papelada pronta antes de o paciente sair |
| Reviews | 4 | pede avaliação, escreve resposta, pega o insatisfeito | Pede no dia seguinte e avisa o dono dos insatisfeitos |
| Clinic ops | 7 | reposição de estoque, log de esterilização | Estoque e registros rastreados |

Base de tudo: camada **Knowledge** (lista de preços, políticas da clínica, FAQ de pacientes, códigos de item).

## Nível de detalhe esperado, por agente (exemplo: Booking agent)

```
Nome: Booking agent        Departamento: Front desk
Gatilho: paciente pede horário (ligação, WhatsApp ou formulário)
Entrada: nome, procedimento desejado, preferência de dia e turno
Ação: 1) consulta a agenda da cadeira  2) propõe 2 horários  3) registra o escolhido
      4) envia confirmação  5) agenda lembrete de 24h
Saída: consulta marcada e confirmação enviada
Ferramenta: agenda (Google Calendar ou o sistema da clínica) + WhatsApp + LLM
Métrica de sucesso: % de pedidos que viram consulta marcada sem humano
Humano entra quando: urgência, dor forte, caso fora do cadastro de procedimentos
```

## Dashboard "de ontem" (para o vídeo de venda, valores só ilustrativos)

64 ligações atendidas, 96% das cadeiras preenchidas, 18 recalls agendados, 5 gaps preenchidos, 27 claims preparados, 9 novas avaliações. Para um cliente real, esses números só valem depois de medidos no piloto.
