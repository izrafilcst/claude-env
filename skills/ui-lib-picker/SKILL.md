---
name: ui-lib-picker
description: Escolhe, entre as bibliotecas de UI React já verificadas (Componentry, Space UI, Skecher UI, Planes, Arc UI), a mais adequada a um projeto, a partir do tipo (landing, portfólio, dashboard, app de IA, auth e settings), da stack, do público e da licença, e gera um prompt pronto para o Claude ou o v0 aplicá-la, com checklist de acessibilidade e performance. Use quando o usuário pedir uma biblioteca de UI ou componentes animados, uma interface com cara de cara, ou quiser decidir entre elas. Não instala nada e não escolhe biblioteca cuja licença não permita o uso pedido.
---

# ui-lib-picker

A escolha se apoia nas fichas de verificação de 2026-12 resumidas em `references/matriz.md`. É leitura de documentação e de código por grep, não auditoria nem medição.

## Entradas

Pergunte só o que faltar, no máximo 3 perguntas:
- **Tipo de projeto:** landing, portfólio, dashboard, app de IA, ou auth e settings.
- **Uso:** pessoal, comercial ou para cliente. Isso decide a licença.
- **Stack e público:** React ou Next.js, Tailwind, shadcn; celular simples ou não; restrição de performance.

## Passos

1. Leia `references/matriz.md`.
2. **Elimine por licença.** Uso comercial ou para cliente tira a Skecher UI (sem licença). Planes fica fora de produção. Código que o usuário não pode revisar não entra.
3. **Escolha pelo tipo** na matriz: tela de trabalho (dashboard, auth, settings) pede componente sóbrio; vitrine (landing, portfólio) aceita efeito de impacto.
4. **Aplique a regra do tempero:** uma biblioteca de efeitos por projeto e no máximo 1 ou 2 efeitos de destaque por tela. Em celular simples, evite os componentes com WebGL ou shader.
5. **Entregue** uma escolha principal, um plano B, o que foi descartado e por quê, e as condições de uso (por exemplo "só a parte grátis").
6. **Gere o prompt pronto** (modelo abaixo) e os dois checklists.

## Prompt pronto (modelo)

```
Contexto: <projeto, tipo de tela, stack (React/Next, Tailwind), público e dispositivo>.
Use a biblioteca <nome> (<parte grátis ou paga>) e só ela para efeitos. No máximo <1 ou 2> efeitos de destaque nesta tela: <quais>.
Antes de instalar qualquer coisa: me mostre o comando e o diff que ele escreveria no projeto. Não rode `npm install` por palpite de nome nem conecte MCP da biblioteca.
Requisitos: respeitar `prefers-reduced-motion` (reduzir ou desligar, não só encurtar), foco visível por teclado (`focus-visible`), contraste AA, `aria-label` em botão só com ícone, sem WebGL em celular simples <se aplicável>.
Consulte a documentação da biblioteca para os nomes reais dos componentes: não invente nomes.
Entregue: a lista de componentes escolhidos, o código, e o checklist abaixo preenchido.
```

## Checklists

- **Acessibilidade:** reduced-motion testado com a preferência ligada, foco visível, contraste AA, leitor de tela (rótulos), tudo operável por teclado.
- **Performance:** no máximo 1 canvas WebGL por página e pausado fora da tela, medição em celular simples antes e depois (LCP até 2,5 s, INP até 200 ms, CLS até 0,1, limites do Google a conferir na doc atual), tamanho de bundle medido por você (as docs das bibliotecas não informam).

## Regras

- Não instala nada. Código vindo de CLI ou MCP de biblioteca é de terceiros: revisar o diff e passar pelo `repo-vetter` se houver dúvida.
- Se o pedido for usar uma biblioteca que a licença não permite (por exemplo Skecher UI em produto de cliente), recuse e proponha a alternativa da matriz.
- Efeito não serve para urgência falsa nem para esconder a saída (ver guia de psicologia de produto).

## Limites

- Só cobre as 5 bibliotecas verificadas. Outras passam antes pelo `repo-vetter`.
- Polir ou criticar uma tela já feita: `impeccable` ou `ecc:make-interfaces-feel-better`. Definir a direção visual: `ecc:frontend-design-direction`.
- Testes e resultados: `tests/CASOS.md`.
