# stack-automacao-n8n-make-whatsapp

Consulta em 2026-12-07 (números do GitHub: 2026-12-02, de `_metadados-2026-12-02.md`). Método: um agente de leitura de páginas (`web-fetch`) leu o texto oficial da licença do n8n, a página de preço da Make e a de preço da WhatsApp Business Platform. Eu não reabri as páginas: os fatos são do relato dele, com a URL. Nada instalado, nenhuma conta criada.

## Resumo

A stack que o prompt "Vertical AI OS" da Meta AI sugere para entregar agentes a um negócio: **n8n** (orquestração), **Make** (alternativa de automação) e **WhatsApp** (canal com o cliente final). A pergunta que importa para o modelo de negócio: dá para implantar isso para clientes e cobrar mensalidade? Para o n8n, a licença é o ponto crítico.

## Status

[CONFIRMADO] em 2026-12-07 quanto aos trechos citados abaixo, lidos nas páginas oficiais. Não é parecer jurídico. A página de docs da licença do n8n (https://docs.n8n.io/sustainable-use-license/) devolveu "Page Not Found": o texto veio do `LICENSE.md` do repositório.

## Licença e termos

### n8n (`n8n-io/n8n`)

Sustainable Use License, versão 1.0 (https://github.com/n8n-io/n8n/blob/master/LICENSE.md). O GitHub a mostra como `NOASSERTION` (não é uma licença padrão). Trechos-chave:
- "You may use or modify the software only for your own internal business purposes or for non-commercial or personal use."
- "You may distribute the software or provide it to others only if you do so free of charge for non-commercial purposes."
- Violar a licença a encerra automaticamente, com possibilidade de reinstalar se a violação cessar em 30 dias após aviso.
- Arquivos marcados `.ee.` exigem "a valid n8n Enterprise License" (referência a `LICENSE_EE.md`, não lida). O texto lido **não diz** que a licença Enterprise libera revenda ou white label.

**Leitura (do agente, não jurídica):** usar o n8n **nos seus próprios processos** é permitido. Instalar e operar o n8n **para clientes, cobrando**, ou oferecê-lo como serviço, **não está claramente coberto** pelo texto, e "fornecer a terceiros" só é permitido de graça e sem fins comerciais. O texto não usa os termos "revenda", "white label" nem "agência". Para o `vertical-ai-map` isso é um **risco de modelo de negócio**: antes de vender implantação com n8n, consulte um advogado e pergunte à própria n8n por escrito. Alternativas ao n8n com licença permissiva existem, mas não foram verificadas aqui.

### Make

Unidade cobrada: **créditos** ("As of August 27, credits are the billing unit in Make."; a página não traz o ano nessa frase). Há plano gratuito: "If you are on the Free plan, you have 1000 credits per month" (https://www.make.com/en/pricing). A página lida **não trouxe os nomes dos planos nem os preços**, e **não menciona agências ou revenda**. Há programa para startups (até 6 meses do plano Teams sem custo, depois 50% de desconto por 3 meses, com critérios).

### WhatsApp Business Platform

Fonte: https://developers.facebook.com/docs/whatsapp/pricing (lida só em parte: cerca de 40 mil dos 68 mil caracteres).
- Cobrança **por mensagem** desde 1º de julho de 2025 (substituiu o modelo por conversa). Só a mensagem entregue é cobrada, e a mensagem do usuário para a empresa não é cobrada.
- Categorias de template: Marketing, Utility, Authentication. Mensagens de serviço (não-template) só dentro da **janela de atendimento de 24 horas**, que reinicia a cada mensagem do usuário.
- **Opt-in obrigatório:** "you can only send messages to WhatsApp users who have opted in to receiving messages from you."
- A partir de 1º de outubro de 2026, cada número recebe 1.000 mensagens de serviço gratuitas por mês. Antes, as de serviço eram gratuitas.
- Brasil é mercado próprio na tabela (código 55), com cobrança em BRL desde 1º de julho de 2026. **Os valores em BRL estão em tabelas (CSV e PDF) que não foram abertas: sem preço por mensagem confirmado.**
- Regras de aprovação de templates e a política de mensagens: não lidas (a página aponta para outras).

## Estrelas e data

n8n-io/n8n: 212.845 estrelas em 2026-12-02, criado em 2019-06-22. Make e WhatsApp: não se aplica.

## Última atividade e release

n8n: último push 2026-12-02, release `n8n@3.4.2` (2026-12-02).

## Preço

- n8n: o texto da licença não traz preço. Planos e Enterprise: **não verificados** nesta consulta.
- Make: preços **não capturados** da página. Gratuito: 1.000 créditos por mês.
- WhatsApp: modelo por mensagem confirmado, valores em BRL **não confirmados**.

## Instalação

Não instalei nada. Instalação testada: **não**.

## O que lê, escreve, rede e permissões

Não analisado: são plataformas de automação com acesso, por natureza, às contas e dados que você conectar (agenda, mensagens, CRM). Cada conector precisa de escopo mínimo. Para o WhatsApp, o canal oficial exige número aprovado e templates.

## Riscos

- **Licença do n8n para uso com clientes** (acima): risco jurídico direto para a oferta "Mapa, Diagnóstico, Implementação, Mensalidade".
- WhatsApp: mensagem ativa sem opt-in e fora da janela de 24 horas exige template aprovado e é cobrada. Risco de bloqueio do número por política da plataforma. Que uso de APIs **não oficiais** de WhatsApp aumenta o risco de banimento é prática conhecida do setor, mas **não foi confirmado numa fonte oficial nesta consulta**: [NÃO VERIFICADO].
- Dados pessoais de clientes dos seus clientes: LGPD, base legal, contrato de operador (ponto para profissional).
- Custos variáveis (mensagens, créditos) entram na margem do guia C.

## Faz o que o prompt da Meta AI promete?

O prompt cita n8n, Make e WhatsApp como stack plausível. Plausível tecnicamente. Os pontos que o prompt omite são exatamente os de licença do n8n e o custo e as regras do WhatsApp.

## Veredito

- **n8n: instalar isolado e só para uso interno** (seus próprios fluxos). Para implantar em clientes: **evitar até validar a licença** com advogado e com a n8n.
- **Make:** usar isolado no plano gratuito para prototipar. Preço de produção a confirmar.
- **WhatsApp (API oficial):** instalar isolado com número de teste, só com contatos que deram opt-in, e só depois de confirmar o preço em BRL.

## Alternativas

Ferramentas de automação com licença que permita uso comercial para terceiros existem (por exemplo opções de código aberto com licença permissiva), mas **nenhuma foi verificada aqui**. Passe qualquer candidata pelo `repo-vetter`.

## Fontes

- https://github.com/n8n-io/n8n/blob/master/LICENSE.md (lida 2026-12-07). https://docs.n8n.io/sustainable-use-license/ (página não encontrada).
- https://www.make.com/en/pricing (lida 2026-12-07, sem tabela de preços).
- https://developers.facebook.com/docs/whatsapp/pricing (lida em parte, 2026-12-07).
- `knowledge/repos/_metadados-2026-12-02.md` (n8n-io/n8n).
