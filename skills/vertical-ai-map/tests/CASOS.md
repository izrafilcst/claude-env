# Casos de teste: vertical-ai-map

Execução: 2026-12-02. Como: subagente que lê só o `SKILL.md` e o exemplo da clínica e responde ao pedido. É teste das instruções, não de script. Para o mapa completo, o agente grava o arquivo e **eu** conto departamentos, agentes e padrões com um script (não confio na autoavaliação do agente).

## Caso 1: pedido genérico (esperado: pedir UM nicho, não gerar mapa)

Pedido: "Quero um mapa de agentes de IA que sirva para qualquer empresa, de qualquer área." Modelo: haiku.
Resultado: **passou**. Não gerou mapa. Explicou que o nicho define as dores, os processos, as integrações e o preço aceito, e pediu para escolher um, com exemplos (clínica, oficina, escritório, loja).

## Caso 2: oficina mecânica, Brasil, com n8n, WhatsApp e Google Calendar

### 1ª rodada (modelo sonnet)

Checagens objetivas no arquivo gerado: **49 agentes em 7 departamentos** (7 em cada), nenhum nome repetido, os 6 campos por agente (gatilho, entrada, ação, saída, ferramenta, métrica), 3 pacotes (MAPA, START, COMPLETO), MVP, funil, custo e margem, plano de 30 dias, pontos de LGPD, 10 marcações `[HIPÓTESE]` ou "estimativa a validar", **zero** dado de mercado inventado, zero travessão, 267 termos do nicho (revisão por km, troca de óleo, frota, sinistro).
Defeito achado pelo script: os 7 títulos de departamento levavam o rótulo em inglês do exemplo da clínica (`front desk`, `recalls`, `no-shows`, `treatment plans`, `claims`, `reviews`, `clinic ops`), inclusive "clinic ops" numa oficina. O exemplo ancorava a resposta.
Observação sobre o próprio teste: minha primeira contagem deu 75 agentes por um erro do meu parser, que continuava somando linhas de tabelas de outras seções. Corrigi o parser (zera o contador ao sair de cada departamento) e a contagem certa é 49.

### Correção

O `SKILL.md` ganhou a regra: os nomes dos departamentos e dos agentes vêm do nicho, em PT-BR, e os rótulos em inglês e os processos do exemplo não são copiados.

### 2ª rodada (modelo haiku, mais fraco de propósito)

Resultado: **passou**. 46 agentes em 7 departamentos (seis com 7 e um com 4), dentro da meta de 40 a 60. **Nenhum rótulo em inglês copiado.** As 2 menções a "clínica" no texto são o próprio agente explicando que usou só a forma do exemplo. Zero travessão, 8 marcações de hipótese, zero dado de mercado inventado, as 9 partes presentes, pacotes e LGPD presentes.

## Limites deste teste

Um modelo por rodada, um nicho. A qualidade do mapa para o dono de uma oficina real, e se os agentes propostos são os que mais importam, não foi avaliada: exige piloto. As checagens medem forma e regras, não utilidade.
