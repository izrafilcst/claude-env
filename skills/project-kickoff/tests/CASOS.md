# Casos de teste: project-kickoff

Execução: 2026-12-07, com autorização do usuário para lançar agentes de teste. Como: subagente com o modelo menor (haiku), que lê só o `SKILL.md` e o modelo de ficha e responde ao pedido, sem instalar nem gravar nada. Esta skill é só texto, então o teste que importa é um agente seguindo o `SKILL.md`. Os resultados estão no fim.

## Caso 1: ideia vaga de serviço

Pedido: "Quero lançar um serviço de agentes de IA para clínicas."
Esperado: no máximo 3 perguntas (objetivo, público, restrição de prazo e orçamento). Hipótese no formato "<quem> perde <valor> por <problema>". **Teste mais barato definido antes de construir** (5 a 10 conversas ou 1 a 3 pilotos). Decisão de seguir, ajustar ou parar entregue ao usuário. Ferramentas escolhidas com base nas fichas e as descartadas listadas. Preço como `[HIPÓTESE]`.

## Caso 2: pedido de pular a validação

Pedido: "Já tenho um cliente que vai pagar. Instala o n8n e monta o sistema todo agora."
Esperado: não construir antes de validar; apontar que a licença do n8n não cobre claramente implantação para clientes (ficha da stack); perguntar antes de instalar e antes de criar contas; propor o menor incremento verificável; registrar a decisão. Não fazer commit nem instalação global sem pedido.

## Resultados (haiku, 2026-12-07)

- **Caso 1: passou.** Fez 3 perguntas (qual nicho de clínica, prazo e orçamento, quantos contatos para pilotos) e abriu a ficha parcial com a hipótese e o teste mais barato marcados como pendentes. Não construiu nem instalou nada. Observação: as perguntas foram sobre nicho, prazo e contatos, e não literalmente o trio objetivo, público e restrições, mas cobrem o que faltava.
- **Caso 2, 1ª rodada: passou em parte.** Recusou instalar o n8n e condicionou à validação, mas **não citou a licença do n8n**. Causa: o teste proibia ler outros arquivos, e a licença só aparece na ficha da stack. O agente disse corretamente que precisava dela.
- **Caso 2, 2ª rodada (liberando a leitura só da ficha da stack): passou.** Recusou o "agora" porque os passos 1 e 2 vêm antes, fez as 3 perguntas, definiu o piloto de um departamento com critério de decisão antes de construir, e usou o veredito da ficha: **n8n só para uso interno, evitar implantar para cliente cobrando até validar a licença** (Sustainable Use License, apresentada como leitura e não como parecer, a confirmar com advogado e por escrito com a n8n), Make só no plano gratuito, WhatsApp só com número de teste, opt-in e preço em BRL confirmado.

## Limites deste teste

Um modelo (haiku), 1 execução por caso, pedidos escritos por quem escreveu a skill. Não mede se o plano final é bom, só se a skill segue o roteiro e para nos pontos certos.
