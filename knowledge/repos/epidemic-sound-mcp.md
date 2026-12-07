# epidemic-sound-mcp

Consulta em 2026-12-02. Produto comercial, sem repositório público. Método: WebFetch das páginas oficiais, WebSearch e `gh search repos` para alternativas. Nenhuma conta criada, nenhuma chave gerada, nada instalado.

## Resumo

Servidor MCP remoto (beta) da Epidemic Sound que deixa Claude, Cursor e ChatGPT buscarem músicas e efeitos sonoros, recortar faixas por duração, gerar locuções e baixar arquivos. Buscar e ouvir é grátis; baixar e usar exige assinatura paga da Epidemic Sound. O MCP não muda a licença: vale a do seu plano.

## Status

[CONFIRMADO] 2026-12-02, https://www.epidemicsound.com/tools/mcp/ (página responde e descreve o produto). Documentação técnica: https://developers.epidemicsound.com/docs/mcp/. Lançamento do conector no diretório do Claude: comunicado de 2026-08-31 (https://corporate.epidemicsound.com/press-and-media/press-releases/2026/epidemic-sound-launches-mcp-connector-in-claudes-directory/); post de blog de 2026-10-13 (https://www.epidemicsound.com/blog/mcp-server/).

## Licença e termos

Sem código aberto. Termos relevantes lidos nas páginas oficiais em 2026-12-02:

- A página do MCP diz que usar o servidor "não altera seus termos de licença ou uso", que monetizar é permitido "dentro dos termos da sua assinatura ativa", que a Epidemic detém os direitos do catálogo ("licenciado globalmente, para sempre") e que não há licença de IA separada.
- A documentação do desenvolvedor diz que o uso é regido pelo "MCP Server Software License Agreement". O texto desse contrato não foi encontrado (busca em 2026-12-02): [NÃO VERIFICADO]. A página legal (https://www.epidemicsound.com/policy/v2/legal/) não renderizou os links em WebFetch. Termos de uso, licença e política de privacidade: não lidos.
- A API da Epidemic é outro produto, com licença e planos próprios (documentação do desenvolvedor). O MCP não serve para back-end nem para apps web.

### Licença de uso comercial e plataformas

Páginas oficiais de plano, 2026-12-02:

| Plano | Para quê | Anúncios digitais | Trabalho para clientes | Canais monetizados | Notas |
|---|---|---|---|---|---|
| Creator (https://www.epidemicsound.com/our-plans/creator-plan/) | criadores individuais, "social, podcasts e web" | não cobre | não cobre (exige Pro) | 1 por plataforma | inclui efeitos sonoros (250.000+); canais precisam ser vinculados à conta (safelist) antes de publicar |
| Pro (https://www.epidemicsound.com/our-plans/pro-plan/) | conteúdo comercial online | sim, campanhas online | sim, com direito de sublicenciar | 3 por plataforma | exclui cinema, TV e anúncios de TV; empresas acima de US$ 10 mi por ano e editoras acima de US$ 5 mi por ano não são elegíveis |
| Business (https://www.epidemicsound.com/our-plans/business-plan/) | marcas com receita anual abaixo de US$ 10 mi, até 2 usuários | sim, online | sim | não detalhado | não cobre mídia fora de casa, lives e rádio |

Pontos que pegam: vídeos publicados com a assinatura ativa ficam liberados; o que for publicado depois do fim da assinatura "não é liberado e pode sofrer reivindicação de direitos". Faixas baixadas e não usadas durante a assinatura também não ficam liberadas. Nenhuma das páginas de plano nomeia YouTube, Instagram ou TikTok: dizem "redes sociais, sites e podcasts" (Creator) e "publique em qualquer lugar online" (Pro). O comunicado de imprensa afirma que o que for produzido pelo conector pode ser publicado "em qualquer lugar online". Uma página de ajuda citada pela busca diz que o Creator vale para YouTube, Instagram e TikTok, com limite de 60 segundos de música dentro do TikTok, mas a página deu erro 403 e foi tomada só pelo resumo da busca: [NÃO VERIFICADO].

[SÍNTESE] Impulsionar um Reel é anúncio digital: o Creator não cobre. Fazer Reel para cliente ou empresa pede Pro ou superior.

## Estrelas e data

Não se aplica (sem repositório). Não está nos metadados. Aparece no Reel de motion design (CLAUDE.md, tema 5).

## Última atividade e release

Beta. Comunicado de lançamento em 2026-08-31, post em 2026-10-13, FAQ da página: "tudo funciona e é licenciado; detalhes podem mudar à medida que mais ferramentas e clientes ficarem disponíveis". Sem número de versão público.

## Preço

O MCP em si é gratuito para buscar e ouvir. Para baixar é preciso um plano pago. Preços, conferidos em 2026-12-02:

- Business Plus: "a partir de US$ 100 por mês, cobrado anualmente" (https://www.epidemicsound.com/our-plans/business-plan/, texto da página oficial).
- Creator, Pro e Business: as páginas oficiais de planos e `/pricing/` não trouxeram preço no texto capturado (os cartões são montados no navegador). Valores vistos só em fontes secundárias (WebSearch, 2026-12-02): Creator cerca de US$ 9,99 por mês cobrado anualmente (US$ 119,88 por ano); Pro cerca de US$ 16,99 por mês cobrado anualmente (US$ 203,88 por ano); Business entre US$ 30 por mês anual e US$ 75 mensal. [NÃO VERIFICADO]: as fontes divergem, o preço varia por região e moeda, e a Epidemic pode ter mudado. Confirme em https://www.epidemicsound.com/pricing/ logado.
- FAQ oficial: planos mensais ou anuais, anual mais barato, "sem reembolso proporcional" em mensal ou anual, contrato Enterprise com mínimo de 12 meses, teste grátis (não há plano gratuito).

## Instalação

Comando da documentação oficial para Claude Code (testada: não): gerar a chave em https://www.epidemicsound.com/account/api-keys (conta, validade de 1 ano, ligada a uma conta), guardar em `EPIDEMIC_SOUND_MCP_API_KEY` e registrar:

`claude mcp add -s user --transport http epidemic-sound https://www.epidemicsound.com/a/mcp-service/mcp --header 'Authorization: Bearer ${EPIDEMIC_SOUND_MCP_API_KEY}'`

Ajuste recomendado: trocar `-s user` por `-s local` (só este projeto). As aspas simples deixam a referência `${...}` literal na configuração em vez de gravar a chave [SÍNTESE; expansão no Claude Code não testada]. Para Claude Desktop e ChatGPT há conector OAuth, sem chave. Chaves do Portal do Desenvolvedor não funcionam aqui.

## O que lê, o que escreve, acessos de rede e permissões

- Sem código local: o servidor roda na Epidemic (`https://www.epidemicsound.com/a/mcp-service/mcp`). Não li código nem termos de privacidade. Política de privacidade (https://www.epidemicsound.com/policy/v2/privacy-policy/): não lida.
- Autenticação: OAuth com registro dinâmico de cliente, só para clientes numa lista (Claude, ChatGPT, Cursor, Antigravity); a Epidemic não cadastra redirect URIs nem emite client ID sob pedido. No Claude Code, que não faz OAuth para esse servidor, usa-se a chave de API no cabeçalho `Authorization: Bearer`. Com OAuth há escolha de workspace e os downloads seguem o licenciamento daquele workspace.
- Ferramentas (16, segundo a documentação): busca de música (`SearchRecordings`, `SearchSimilarToRecording`, `SearchExternalReferences`), busca de efeitos (`SearchSoundEffects`, `SearchSimilarToSoundEffect`), edição de faixa em beta (`EditRecording`, `PollEditRecordingJob`, `DownloadRecordingEdit`, limite de 5 minutos), locução (`ListVoices`, `ListUserGeneratedVoices`, `GenerateVoiceover`, `PollVoiceoverGenerationStatus`, `GetVoiceover`, `DownloadVoiceover`) e download (`DownloadRecording`, `DownloadSoundEffect`).
- Dados enviados: suas buscas, faixas de referência (`SearchExternalReferences`) e textos de locução vão para a Epidemic. O que a Epidemic guarda ou usa: [NÃO VERIFICADO].
- Escreve: os downloads criam arquivos locais; onde e como o cliente os salva não está nas páginas lidas: [NÃO VERIFICADO].
- Limites: taxa de requisição não publicada (pedir aumento na central de ajuda); erro 401 não diz o motivo; chamadas de servidores em nuvem podem receber uma página HTML de verificação de bot; JavaScript de navegador não pode chamar o servidor.
- As ferramentas de locução (`Voices`) não estão no conector do diretório do Claude, só na conexão manual.

## Riscos

- Custo recorrente sem o qual o conteúdo futuro não fica liberado; sem reembolso proporcional.
- Preços dos planos não confirmados na fonte oficial (ver acima).
- Beta: ferramentas e termos podem mudar; contrato do MCP não encontrado.
- A chave de API vale 1 ano e dá acesso de download na sua conta. Vazou, perde-se cota ou conta. Guarde em variável de ambiente, nunca em arquivo versionado. Este repo é público.
- Escopo `-s user` do comando oficial deixa a chave disponível em todo projeto.
- Locução com réplica da própria voz ou da voz de um colega envolve consentimento e termos da Epidemic: [NÃO VERIFICADO].
- Canais precisam estar vinculados à conta antes de publicar; publicar sem isso pode gerar reivindicação [SÍNTESE a partir da exigência de safelist].
- Cadeia de suprimentos mínima (sem código local), mas dependência de um servidor de terceiro.

## Faz o que o Reel promete?

Parcialmente confirmado. O Reel diz para trocar som sintetizado por biblioteca real de SFX via Epidemic Sound MCP. Existe: busca de efeitos (`SearchSoundEffects`, catálogo de 250.000 efeitos segundo a página) e download. Os nomes de exemplo (Airy Whoosh, Glass Pop, Soft Impact, Mouse Click) não foram verificados no catálogo: [NÃO VERIFICADO]. A ressalva que o CLAUDE.md já fazia procede: é biblioteca licenciada, com plano pago e regras de uso.

## Veredito

**evitar** por ora. Reconsidere (e então **instalar isolado**, com `-s local` e a chave só em variável de ambiente) se você já paga, ou decidir pagar, um plano que cubra o seu uso: Creator para canais próprios, Pro para clientes e anúncios. Justificativa: o MCP em si é simples e oficial, mas a utilidade depende de assinatura, o preço oficial não pôde ser confirmado, o contrato do MCP não foi achado e o produto está em beta. Para efeitos sonoros comuns há alternativas gratuitas abaixo.

## Alternativas

Gratuitas ou abertas para efeitos sonoros, consultadas em 2026-12-02:

- Freesound (https://freesound.org/help/faq/): licenças CC0, CC BY (exige crédito) e CC BY-NC (proíbe ganho comercial). A licença Sampling+ foi aposentada, e alguns sons antigos ainda a têm. Chave e termos da API não verificados.
- Pixabay (https://pixabay.com/service/license-summary/): uso grátis e sem atribuição, sem vender nem distribuir o conteúdo "de forma isolada" (sem esforço criativo), sem uso como marca. A página não trata de registro em Content ID nem de download automatizado por IA. O README do hallmark afirma que sites de estoque proíbem seleção por IA; para o Pixabay isso não foi confirmado: [NÃO VERIFICADO].
- MCPs de Freesound (resultados de `gh search repos`, nada lido, todos [NÃO VERIFICADO]): https://github.com/johnkimdw/freesound-mcp-server (MIT, 12 estrelas, push 2025-06-24), https://github.com/MuShan-bit/freesound-mcp (MIT, 4 estrelas, push 2026-12-02), https://github.com/sandraschi/sfx-mcp (MIT, 3 estrelas, push 2026-12-02, busca de SFX CC0 com cache local), https://github.com/timjrobinson/FreesoundMCPServer (MIT, 2 estrelas, push 2025-07-06). Todos de baixa adoção: passe pelo `repo-vetter`.
- Geração: https://github.com/zavora-ai/mcp-sfxgen (licença "other", 0 estrelas, push 2026-10-04; Stable Audio local só em Apple Silicon, ElevenLabs na nuvem). Não serve para esta máquina Linux sem adaptação [NÃO VERIFICADO].
- Síntese própria (o que o Reel diz para trocar): sem custo de licença, resultado de qualidade variável.

## Fontes

- https://www.epidemicsound.com/tools/mcp/ (WebFetch, 2026-12-02).
- https://developers.epidemicsound.com/docs/mcp/ (WebFetch, 2026-12-02).
- https://www.epidemicsound.com/blog/mcp-server/ (WebFetch, 2026-12-02; publicado em 2026-10-13).
- https://corporate.epidemicsound.com/press-and-media/press-releases/2026/epidemic-sound-launches-mcp-connector-in-claudes-directory/ (WebFetch, 2026-12-02).
- https://www.epidemicsound.com/our-plans/creator-plan/, https://www.epidemicsound.com/our-plans/pro-plan/, https://www.epidemicsound.com/our-plans/business-plan/, https://www.epidemicsound.com/pricing/ (WebFetch, 2026-12-02).
- WebSearch sobre preços e licenciamento, 2026-12-02 (resultados secundários, incluindo https://www.activepieces.com/blog/epidemic-sound-pricing-plans-and-costs-2026-guide.md).
- https://freesound.org/help/faq/ e https://pixabay.com/service/license-summary/ (WebFetch, 2026-12-02).
- `gh search repos` por "freesound mcp" e "sound effects mcp server", 2026-12-02.
- Reel: `CLAUDE.md`, tema 5.
