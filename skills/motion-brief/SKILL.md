---
name: motion-brief
description: Gera o brief de direção criativa de um vídeo de produto, demo ou animação de interface, para o resultado não parecer feito por IA. Entrega as decisões por princípio (contraste, velocidade e easing, transformação), o storyboard por cena, a lista de efeitos sonoros com o momento de cada um e a licença a conferir, e o roteiro de gravação da interface real em vez de mockup. Use quando o usuário pedir para dirigir, roteirizar ou animar uma demo, um vídeo de produto ou um motion de UI. Não anima, não edita e não baixa som: para implementar em código use ecc:motion-patterns.
---

# motion-brief

Tese do Reel de @withian.t (tema "Motion design com Claude" do CLAUDE.md, [NÃO VERIFICADO]): o Claude não entende motion e anima de forma sintética. A correção é direção criativa. A execução pode ser delegada, a direção não. Esta skill entrega a direção. O usuário aprova antes de qualquer render.

## Entradas

Pergunte só o que faltar, no máximo 3 perguntas:
- O que será mostrado (produto ou fluxo), duração, formato (vertical 9:16, horizontal 16:9) e onde será publicado (isso define a licença do áudio).
- Tom (calmo, enérgico, premium) e uma referência visual.
- Ferramentas (editor de vídeo, Remotion, CSS ou Framer Motion) e se já existe assinatura de alguma biblioteca de SFX.

## Passos

1. **Três decisões, uma por princípio**, para cada cena:
   - **Contraste:** o que se destaca por tamanho, velocidade, cor ou posição. Um foco por cena.
   - **Velocidade e easing:** para cada movimento, distância, duração e curva. Entrada em ease-out, saída em ease-in, deslocamento contínuo em ease-in-out. Nunca linear em UI. O Reel mostra um gráfico de velocidade (500 px/s com curva de easing): use o formato (pico e curva), não o número, como regra. Valores de duração são **ponto de partida [HIPÓTESE]**, o usuário ajusta olhando.
   - **Transformação:** em que o elemento se transforma (escala, morph, deslocamento) e como a cena seguinte continua o mesmo objeto em vez de cortar.
2. **Storyboard:** uma linha por cena com tempo, o que aparece, movimento (propriedade, distância, duração, easing), ponto de foco e texto na tela.
3. **Som:** uma lista por evento (transição, aparição de elemento, impacto suave, clique), com termos de busca, duração alvo e o tempo exato em que entra. A fonte do som é escolha do usuário, nesta ordem de cautela: (a) biblioteca que ele já assina e cuja licença cobre a plataforma de publicação; (b) CC0 ou licença livre conferida; (c) síntese própria. O brief **lista**, não baixa, e anota a licença a conferir.
4. **Roteiro de gravação da interface real**, não mockup: estado inicial do app (dados limpos, sem informação pessoal), passos exatos de clique, o que mostrar em cada um, resolução e taxa de quadros. Formas de gravar, da mais simples à mais complexa: OBS operado manualmente, gravação de vídeo do navegador pelo Playwright, e só por decisão do usuário um MCP de OBS (ver as ressalvas abaixo).
5. **Checklist final:** um foco por cena, nenhuma curva linear, nenhum dado pessoal na gravação, licença do áudio anotada por faixa, direção aprovada pelo usuário antes de renderizar.

## Formato da saída

```
# Brief: <nome> (formato, duração, plataforma)
Decisões: contraste ... | velocidade e easing ... | transformação ...
Storyboard: | cena | tempo | aparece | movimento (prop, distância, duração, easing) | foco | texto |
Som: | evento | tempo | termos de busca | duração | fonte e licença a conferir |
Gravação real: estado inicial | passos | resolução | como gravar
Checklist: ...   Decisões que são do usuário: ...
```

## Ressalvas sobre ferramentas do Reel (fichas em `knowledge/repos/` deste projeto)

- **Epidemic Sound MCP:** produto comercial em beta. Baixar exige plano pago, o preço oficial não foi confirmado e o contrato do MCP não foi achado. Só entra se o usuário já assina um plano que cubra o uso. Alternativas livres: Freesound filtrando CC0, Pixabay conforme a licença atual.
- **OBS-MCP (royshil):** licença GPL-2.0, repositório parado, cerca de 126 ferramentas com acesso à chave de transmissão e conexão `ws://` sem TLS. Evitar. Se o usuário insistir: fixar a versão, rodar em `localhost`, senha forte e bloquear as ferramentas de transmissão.
- Passe qualquer MCP de terceiros pelo `repo-vetter` antes de usar.

## Limites

- Entrega direção, não vídeo. Não anima, não edita, não baixa som e não instala nada.
- Implementação em código de animações de interface: `ecc:motion-foundations`, `ecc:motion-patterns`.
- Testes e resultados: `tests/CASOS.md`.
