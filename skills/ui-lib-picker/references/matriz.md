# Matriz das 5 bibliotecas de UI (referência da skill)

Fonte: fichas em `knowledge/repos/` (consultas de 2026-12-02), versão longa em `knowledge/guias/ui-com-cara-de-caro.md` (manter em sincronia). Leitura por documentação e grep de código, **não é auditoria nem medição**.

## Licença e veredito

| Biblioteca | Licença | Veredito |
|------------|---------|----------|
| Componentry (`harshjdhv/componentry`, componentry.dev) | MIT | Usar isolado. Um efeito por página |
| Space UI (`spaceui.one`, repo `usespaceui/ui`) | Grátis MIT. Pro com licença comercial própria e restrições (sem revender como kit, sem builder de IA que exporte componentes) | Usar isolado, camada grátis |
| Skecher UI (`CoDesign-Spa27/skecher-ui`, skecher-ui.com) | **Nenhuma**: todos os direitos reservados | Só estudo e protótipo. Evitar uso comercial até existir licença |
| Planes (**useplanes.com**, não usplanes.com) | Termos próprios, código Pro fechado, npm `UNLICENSED` | Evitar por enquanto em produção |
| Arc UI (`uiarc.dev`, repo `kuratlielia/arc-library`) | Grátis MIT. Pro com licença própria | Usar isolado, só a parte grátis |

Nunca usar o repo `uiarc-pro-reverse` (engenharia reversa de versão paga).

## Peso e acessibilidade (por grep)

| Biblioteca | WebGL e shaders | reduced-motion citado |
|------------|-----------------|------------------------|
| Componentry | 26 de 63 componentes | 23 de 63 (só 11 dos 26 pesados) |
| Space UI | Orb e shaders | Dos 36 arquivos com `motion`, 30 não citam |
| Skecher UI | `ai-orb`, `liquid-morphology-slideshow` | 29 de 34 |
| Planes | itens Pro sugerem efeitos pesados, não medido | 2 itens grátis lidos, 1 com foco invisível (`focus:outline-none`) |
| Arc UI | uma hero com mesh opcional, baixo consumo, pausa fora da tela | todas as 122 pastas de componentes citam |

Citar `prefers-reduced-motion` no código não prova que funciona: teste com a preferência ligada.

## Matriz biblioteca x tipo de projeto

B = bom, C = com cuidado, E = evitar, V = só como vitrine, "-" = sem indicação.

| Biblioteca | Landing | Portfólio | Dashboard | App de IA | Auth e settings |
|------------|---------|-----------|-----------|-----------|-----------------|
| Componentry | B (1 efeito) | B | E | V | E |
| Space UI (grátis) | C | C | E sem teste | B | E sem teste |
| Skecher UI | E (sem licença) | C (só pessoal) | E | E | E |
| Planes | E | E | E | E | E |
| Arc UI (grátis) | C (hero grátis é limitada) | - | B | C (há `chat-thread`, não uma suíte de chat de IA) | B (conferir locale e acessibilidade) |

Leitura: efeito de impacto serve a vitrine. Tela de trabalho pede componente sóbrio e consistente.
