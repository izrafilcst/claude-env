# Guia E: UI com cara de cara

Base: CLAUDE.md, tema "Bibliotecas de UI React" (Reel de @sahni.ai, [NÃO VERIFICADO]), as fichas em `knowledge/repos/` (consulta de 2026-12-02) e o guia D. Tese: interface cara é **contenção e consistência**, não mais efeito. As leituras de código das fichas foram por grep e documentação, não são auditoria nem medição.

## 1. Critérios (o que olhar antes de qualquer biblioteca)

| Critério | Regra | Como conferir |
|----------|-------|---------------|
| Hierarquia | Um foco por tela, 3 níveis de peso (título, corpo, apoio). O olho vai primeiro para a ação principal | Teste de apertar os olhos: borre a tela e veja o que sobra |
| Espaçamento | Escala única (por exemplo múltiplos de 4 ou 8 px) e mais espaço entre grupos do que dentro deles | Todo valor de espaço vem da escala? |
| Tipografia | 1 família (no máximo 2), 3 ou 4 tamanhos, contraste de peso, linha de leitura confortável | Quantos tamanhos existem na tela? |
| Cor | 1 cor de destaque sobre neutros. Fuja do gradiente roxo genérico que o Hallmark ataca (tema 7) | Contraste de texto normal com pelo menos 4,5:1 (nível AA da WCAG) |
| Motion | Um foco, entrada em ease-out, movimento que explica algo (causa, estado, continuidade) | Se tirar o efeito, a tela perde sentido? Se não, é decoração |

## 2. Regra do tempero

No máximo **1 ou 2 efeitos de destaque por tela** e **uma biblioteca de efeitos por projeto**. Misturar duas bibliotecas de motion dá ritmos diferentes e peso duplicado.

## 3. As 5 bibliotecas, segundo as fichas

| Biblioteca | Licença | Peso (WebGL e shaders) | Acessibilidade (por grep) | Veredito |
|------------|---------|------------------------|---------------------------|----------|
| Componentry (`harshjdhv/componentry`) | MIT | 26 de 63 componentes usam WebGL ou shader | 23 de 63 citam reduced-motion, só 11 dos 26 pesados | Usar isolado, um efeito por página |
| Space UI (`spaceui.one`) | Grátis MIT, Pro com licença comercial própria e restrições (sem revender como kit, sem builder de IA que exporte componentes) | Orb e shaders são o risco | Dos 36 arquivos com `motion`, 30 não citam reduced-motion | Usar isolado, camada grátis |
| Skecher UI (`CoDesign-Spa27/skecher-ui`) | **Nenhuma**: todos os direitos reservados | `ai-orb` e `liquid-morphology-slideshow` | 29 de 34 citam reduced-motion, 31 de 34 têm aria ou foco | Só estudo e protótipo. Evitar uso comercial até existir licença |
| Planes (**`useplanes.com`**, não `usplanes.com`) | Termos próprios, código Pro fechado, npm `UNLICENSED` | Itens Pro sugerem efeitos pesados, não medido | 2 itens grátis lidos, 1 com `focus:outline-none` sem foco visível | Evitar por enquanto em produção |
| Arc UI (`uiarc.dev`, repo `kuratlielia/arc-library`) | Grátis MIT, Pro com licença própria | Uma hero com mesh WebGL opcional, em baixo consumo, que pausa fora da tela | Todas as 122 pastas de componentes citam reduced-motion | Usar isolado, só a parte grátis |

Planes: que o produto do Reel seja este é inferência forte, não fato provado (o domínio do Reel não bate). Nunca use o repo `uiarc-pro-reverse` (engenharia reversa de versão paga).

## 4. Matriz biblioteca x tipo de projeto

B = bom, C = com cuidado, E = evitar, V = só como vitrine, "-" = sem indicação na ficha.

| Biblioteca | Landing | Portfólio | Dashboard | App de IA | Auth e settings |
|------------|---------|-----------|-----------|-----------|-----------------|
| Componentry | B (1 efeito) | B | E | V | E |
| Space UI (grátis) | C | C | E sem teste | B | E sem teste |
| Skecher UI | E (sem licença) | C (só pessoal) | E | E | E |
| Planes | E | E | E | E | E |
| Arc UI (grátis) | C (hero grátis é limitada) | - | B | C (há `chat-thread`, não uma suíte de chat de IA) | B (conferir locale e acessibilidade) |

Leitura: efeito de impacto serve a **vitrine** (landing, portfólio). Tela de trabalho (dashboard, auth, settings) pede componente sóbrio e consistente.

## 5. Orçamento de performance

- Nenhuma das 5 documentações informa tamanho de bundle: meça você. Núcleo Web Vitals do Google (confira na doc atual): LCP até 2,5 s, INP até 200 ms, CLS até 0,1.
- Regra de bolso [HIPÓTESE]: no máximo 1 canvas WebGL por página, pausado fora da tela (o `hero-mesh` do Arc UI faz isso), com quadro estático quando o usuário pede menos movimento.
- Teste em celular simples e com CPU limitada, antes e depois de adicionar a biblioteca.

## 6. Acessibilidade

- **`prefers-reduced-motion`:** reduzir ou desligar, não só encurtar. Citar o recurso no código não prova que funciona: teste com a preferência ligada.
- **Foco por teclado:** nada de `outline: none` sem substituto (`focus-visible`).
- **Contraste** AA, **leitor de tela** (`aria-label` em botão só com ícone), tudo operável pelo teclado.

## 7. Quando NÃO usar

Dashboard denso, auth e settings (poucos efeitos, mais clareza), site de conteúdo, público em aparelho fraco, licença ausente ou incompatível, e qualquer ferramenta que escreva no projeto por MCP sem você revisar o diff.

## 8. Ética (liga ao guia D)

Efeito não vale como urgência falsa (contagem regressiva animada que reinicia), nem para esconder a saída, nem como prova social inventada. Beleza que manipula não é "cara", é dark pattern com acabamento.

## 9. Segurança

Código vindo de CLI ou MCP é código de terceiros: revise o diff do `shadcn add` antes de aceitar. Nunca instale por palpite de nome (a ficha do Arc UI lista homônimos e um pacote com aviso de campanha de pacotes comprometidos). Fixe versões.

## Checklist antes de adotar

`[ ]` licença permite o uso (cliente, comercial) · `[ ]` 1 biblioteca de efeitos só · `[ ]` no máximo 2 efeitos de destaque por tela · `[ ]` testado com reduced-motion ligado · `[ ]` foco visível · `[ ]` medido em celular simples · `[ ]` diff revisado · `[ ]` passou pelo `repo-vetter`.
