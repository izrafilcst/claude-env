# Guia C: gestão de negócios para projeto solo ou equipe pequena

Para quem vende serviço ou produto com IA (por exemplo o "Vertical AI OS" do CLAUDE.md, tema 3) e tem pouco tempo e pouco caixa. Fórmulas e métodos são os consagrados. Números de exemplo são ilustrativos. Regras de bolso marcadas [NÃO VERIFICADO] não têm fonte consultada.

## O que escolhi, e o que deixei de fora

| Técnica | Decisão | Por quê |
|---------|---------|---------|
| Validação de problema (entrevistas e pilotos) | **Usar, 1º passo** | Barata, e evita construir o que ninguém paga |
| Jobs To Be Done | **Usar, versão curta** | Uma frase por cliente ajuda a escolher o 1º departamento ou agente |
| Value Proposition Canvas | **Dentro da validação**, não separado | Um quadro de 6 caixas basta, sem workshop |
| Unit economics (CAC, LTV, payback, margem) | **Usar** | Dizem se o negócio sobrevive antes de escalar |
| Preço por valor e por pacotes | **Usar** | Serviço de IA tem custo baixo e valor alto: preço por hora subestima |
| Serviço produtizado (mapa, diagnóstico, implementação, recorrência) | **Usar, é a espinha** | Transforma consultoria em oferta repetível |
| Funil e métricas (AARRR) | **Usar, versão enxuta** | 4 números, não 5 painéis |
| Kanban ou Shape Up | **Kanban com ciclo de 2 semanas** | Solo não precisa de pitch formal. Shape Up vale com 3 ou mais pessoas |
| Matriz de riscos | **Usar** | 1 página, revisada a cada ciclo |
| SOP | **Usar para o que se repete 3 vezes** | É o que vira skill |
| RACI | **Só com 3 ou mais pessoas** | Solo não tem a quem atribuir |
| OKRs | **Deixar de fora** | Com 1 a 2 pessoas, 1 meta do trimestre e 3 resultados bastam |

## 1. Validação de problema (entrevistas e pilotos)

Quando: antes de construir qualquer coisa. Passo a passo:
1. Escreva a hipótese: "<nicho> perde <valor> por <problema>, e pagaria <faixa> para resolver".
2. Marque 5 a 10 conversas de 20 min com pessoas do nicho. Pergunte sobre o passado ("como foi a última vez que...?"), não sobre o futuro ("você usaria?").
3. Registre: dor citada com as palavras da pessoa, o que já tentou, quanto custa hoje, quem decide a compra.
4. Faça 1 a 3 pilotos gratuitos em troca de depoimento e de dados reais. Meça o que mudou.
5. Decida: seguir, ajustar o nicho ou parar. Registre em `knowledge/decisoes.md`.

Modelo: `Nicho | Quem decide | Dor (frase dele) | Custo hoje | Já tentou | Pagaria? Quanto? | Próximo passo`.
Value Proposition Canvas em uma linha: tarefas do cliente, dores, ganhos, e a sua oferta como alívio de dor e criador de ganho.

## 2. Jobs To Be Done (versão curta)

Quando: ao escolher o que entregar primeiro. Frase: "Quando <situação>, quero <motivação>, para <resultado esperado>." Exemplo: "Quando um paciente liga fora do horário, quero que alguém agende, para a cadeira não ficar vazia." Escolha o job de maior dor e maior frequência.

## 3. Unit economics

Quando: antes de fixar preço e antes de gastar com aquisição.
- **Margem bruta** = (receita - custo direto de entregar) / receita. Custo direto: APIs, WhatsApp, automação, tempo de implementação.
- **CAC** = gasto de aquisição no período / clientes novos no período. Inclua seu tempo, a R$/hora que você aceitaria cobrar.
- **LTV** = ticket mensal × margem bruta × meses médios de permanência.
- **Payback** = CAC / (ticket mensal × margem bruta), em meses.
- Regra de bolso comum em SaaS: LTV maior que 3 vezes o CAC e payback abaixo de 12 meses [NÃO VERIFICADO]. Serve de alerta, não de lei.

Modelo: `Pacote | Preço | Custo direto/mês | Margem | CAC | Permanência (meses) | LTV | Payback`. Preencha com dados dos pilotos, não com palpite.

## 4. Precificação por valor e por pacotes

Quando: depois dos pilotos mostrarem o valor gerado. Passos: estime o valor anual que o cliente ganha (vaga preenchida, hora poupada). Preço = uma fração desse valor, nunca abaixo de custo mais margem-alvo. Ofereça 3 pacotes: **MAPA** (diagnóstico e diagrama), **START** (1 departamento em 7 dias), **COMPLETO** (tudo, com mensalidade). Para cada: incluso, excluído, prazo, preço, garantia. Teste 3 preços em conversas diferentes antes de publicar. Dark pattern de preço: ver guia D.

## 5. Serviço produtizado

Escada: **Mapa** (gratuito ou barato, gera a lista de agentes do nicho) -> **Diagnóstico** (call de 20 min mais proposta) -> **Implementação** (1 departamento) -> **Recorrência** (manutenção e ajuste mensal). Cada degrau tem escopo fechado, prazo e entregável. Use a skill `vertical-ai-map` para o mapa.

## 6. Funil e métricas (AARRR enxuto)

Quando: depois do primeiro cliente. Acompanhe 4 números por semana: **Aquisição** (conversas novas), **Ativação** (diagnósticos feitos), **Receita** (propostas aceitas e valor), **Retenção** (clientes que renovam). Indicação e o resto entram só quando houver volume. Modelo: planilha com 4 colunas e 1 linha por semana. Se um número zera por 3 semanas, mude a ação, não o painel.

## 7. Kanban com ciclo de 2 semanas

Colunas: Ideias, Próximo, Fazendo (máximo 2), Revisão, Feito. A cada 2 semanas: revise o que saiu, o que travou e o que aprendeu. Para equipe de 3 ou mais pessoas, Shape Up (apostas de 6 semanas, sem fila infinita) passa a valer.

## 8. Matriz de riscos

Colunas: Risco | Probabilidade (1 a 3) | Impacto (1 a 3) | Nota (produto) | Resposta | Dono | Revisão. Riscos típicos deste tipo de negócio: dependência de uma API, cliente que deixa de pagar, conta de WhatsApp banida, licença de ferramenta que não permite revenda, dado pessoal vazado, você ficar doente. Trate primeiro nota 6 ou mais.

## 9. SOP e RACI

SOP: quando uma tarefa se repete 3 vezes, escreva o passo a passo em uma página: gatilho, entradas, passos, saída, quem confere. SOP maduro vira skill. RACI (quem Executa, quem é Responsável final, quem é Consultado, quem é Informado) só com 3 ou mais pessoas.

## Checklist legal e fiscal no Brasil (apenas para levar a um profissional)

Não é parecer jurídico nem contábil. Tudo abaixo deve ser validado com advogado e contador.
- **LGPD:** que dados pessoais o seu sistema trata (pacientes, clientes finais)? Você é controlador ou operador? Base legal, aviso de privacidade, retenção e exclusão, quem é o encarregado, contrato com os operadores.
- **CDC:** informação clara de preço, prazo e renovação; publicidade verdadeira; regras de cancelamento e de arrependimento nas vendas à distância.
- **Formalização:** tipo de empresa e enquadramento tributário (os limites de faturamento mudam: conferir os vigentes), CNAE da atividade, emissão de nota fiscal.
- **Contrato:** escopo e o que está fora, prazo, preço e reajuste, propriedade do que é entregue, confidencialidade, responsabilidade por erro do agente, suporte, rescisão e dados ao final.
- **Licenças de ferramentas:** a licença da ferramenta que você entrega ao cliente permite revenda ou uso comercial? Ferramentas com licença própria ou copyleft pedem leitura antes (ver as fichas em `knowledge/repos/`).
- **Canais:** regras do WhatsApp para mensagens ativas (consentimento, modelos aprovados) e termos das redes sociais para automação.
