---
name: vertical-ai-map
description: Gera o mapa de um "Vertical AI OS" para UM nicho: 7 departamentos com 40 a 60 agentes (cada um com gatilho, entrada, ação, saída, ferramenta e métrica), 3 pacotes (MAPA, START, COMPLETO), MVP de 7 dias, funil, custo e margem e plano de 30 dias até o primeiro cliente. Use quando o usuário quiser desenhar, vender ou validar um sistema de agentes de IA para um nicho (clínica, oficina, escritório, loja) ou pedir o mapa de agentes de um negócio. Não fecha preço sem piloto (para preço em profundidade use founder-pricing) e não verifica ferramentas de terceiros (use repo-vetter).
---

# vertical-ai-map

Origem: tema "Vertical AI OS" do CLAUDE.md da base (Reel de @skilltreeos, [NÃO VERIFICADO]) e guia de gestão de negócios. Os números do Reel (58 agentes, dashboard de "ontem") são ilustrativos de marketing, não dado de demanda.

## Entradas

Pergunte só o que faltar, no máximo 3 perguntas:
- **Nicho:** UM só. Se vier "agente de IA genérico" ou dois nichos, peça para escolher um. O nicho entrega as dores, os nomes de processo, as integrações e o preço aceito.
- **País e idioma:** padrão Brasil, PT-BR, preços em R$.
- **Stack:** por exemplo n8n, WhatsApp, Google Calendar e um LLM. Sem preferência, proponha e justifique. Confira a licença de cada ferramenta para revenda ao cliente.

## Passos

1. Leia `references/exemplo-clinica.md`: é o nível de detalhe esperado.
2. **Mapa:** 7 departamentos, 40 a 60 agentes. Cada agente tem nome, gatilho, entrada, ação, saída, ferramenta e métrica de sucesso, mais um workflow escrito de 3 a 6 passos. Nada genérico: use processos, nomes e integrações reais do nicho. Os nomes dos 7 departamentos e dos agentes vêm do nicho, em PT-BR: o exemplo da clínica mostra só a forma e a profundidade, então não copie seus rótulos em inglês (como "recalls", "claims", "clinic ops") nem seus processos. Na base, uma camada Knowledge (preços, políticas, FAQ, códigos de item).
3. **Oferta:** três pacotes. MAPA (diagrama e diagnóstico), START (1 departamento em 7 dias), OS COMPLETO (tudo, com mensalidade). Para cada um: incluso, excluído, prazo, preço em R$, garantia. Os preços são **hipóteses** com a conta de custo ao lado, nunca fato.
4. **MVP de 7 dias:** o único departamento a implementar primeiro, escolhido pela dor mais frequente, com passo a passo por dia e os prompts dos agentes.
5. **Funil:** comentário, DM automática, PDF do mapa, call de diagnóstico de 20 min, proposta, com o texto de cada etapa.
6. **Custo e margem por pacote:** APIs, automação, WhatsApp, LLM e o seu tempo. Use faixas e marque "estimativa a validar".
7. **Plano de 30 dias:** 3 pilotos gratuitos em troca de depoimento e dados, depois 1 pagante. Critério de sucesso de cada piloto.
8. **Pontos para profissional:** LGPD, consentimento para mensagens ativas, licença das ferramentas, contrato. Liste, não dê parecer.
9. Termine com um checklist de ação e ofereça a versão visual em HTML ou SVG técnico.

## Regras

- Não existe dado de demanda no Reel: não invente tamanho de mercado, conversão ou preço praticado. Marque `[HIPÓTESE]`.
- Setores regulados (saúde, jurídico, financeiro): o agente não decide nem dá parecer, humano responde dado sensível, e a LGPD entra no mapa desde o início.
- Valide com pilotos antes de construir o sistema completo.

## Limites

- Este mapa é desenho de oferta, não implementação. Cada ferramenta escolhida passa pelo `repo-vetter` antes de entrar.
- Testes e resultados: `tests/CASOS.md`.
