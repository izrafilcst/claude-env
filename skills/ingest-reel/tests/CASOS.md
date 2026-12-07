# Casos de teste: ingest-reel

Execução: 2026-12-02, nesta máquina. Cada caso diz como foi executado.

## Caso 1: testes unitários com dados sintéticos

Como: `python3 -I -m unittest discover -s skills/ingest-reel/tests` (script real).
Cobre: cabeçalho e aviso da Meta AI colado ao fim da linha anterior abrindo blocos, extração de repo, link, comando, CTA e linha da Meta AI, `main.py` e `findings.json` não contam como link, URL do GitHub vira slug, duplicata por perfil e só por título, seção de índice não conta como tema, bloco de código ignorado, renumeração sequencial com lista de linhas que citam "seção N".
Resultado: **7 testes, todos OK** (1 falhou na primeira rodada: o CTA "Comentar" com maiúscula não era pego. Corrigido com flag de caixa só na primeira palavra, e "comentar sobre" continua não sendo CTA).

## Caso 2: dados reais, 3 cenários

Como: `ingest.py analyze` (script real) sobre `insta-repos/transcricao.md` e `transcricao2.md`.

| Cenário | Esperado | Resultado |
|---------|----------|-----------|
| A: `transcricao.md` contra o CLAUDE.md atual | 6 duplicatas | **6 duplicatas**, todas pelo perfil |
| B: `transcricao.md` contra uma cópia do CLAUDE.md sem os temas 6 a 8 (a situação de antes de hoje) | 3 duplicatas (motion, Obscura, Vertical AI OS) e 3 novos (UI, skills em alta, bot de trading) | **3 duplicatas e 3 novos**, exatamente os esperados |
| C: `transcricao2.md` contra o CLAUDE.md atual | 2 duplicatas (marketing e as 20 psicologias) | **2 duplicatas** (a das 20 psicologias só pelo título: o bloco não tem `@perfil`) |

Defeitos achados pelos dados reais e corrigidos: o bloco sem perfil das 20 psicologias saiu como NOVO (faltava casar pelo título), e `findings.json` e `main.py` eram contados como link.
As linhas "Quer que eu te monte..." foram marcadas como Meta AI em todos os Reels (1 por Reel, 2 no bloco com aviso de áudio).

## Caso 3: renumeração

Como: `ingest.py renumber CLAUDE.md` sobre o CLAUDE.md atual (script real).
Resultado: 14 seções, nenhuma fora de ordem, 5 linhas ainda citam "seção N" por número (as referências que o `SKILL.md` manda trocar pelo título).

## Caso 4: ponta a ponta com agente (2026-12-07)

Como: subagente (sonnet) que lê só o `SKILL.md` e segue todos os passos sobre uma **cópia** do CLAUDE.md, com 2 Reels: um novo e fictício (`@exemplo.dev`, 3 MCPs inventados, com CTA "MCP" e uma oferta da Meta AI) e o Reel real da clínica odontológica (já registrado como tema 3). Eu verifiquei o resultado com um script, não pela autoavaliação do agente.
Resultado: **passou**.
- Seção nova criada pelo template, logo antes de "Princípios transversais", com Fonte (`@perfil`, "Via: Meta AI"), Status `[NÃO VERIFICADO]` e as camadas `[META AI]` e `[SÍNTESE]`. A frase "Quer que eu te monte..." ficou só em `[META AI]`.
- Numeração sequencial de 0 a 14, citações numéricas trocadas por título.
- Reel da clínica detectado como duplicata: **nenhuma seção nova**, o CTA "MAP" não foi repetido (3 ocorrências antes e depois), e o agente acrescentou à seção existente só o que era novo.
- Índice com 4 linhas novas (os 3 repositórios e o domínio, todos `[NÃO VERIFICADO]`) e pendência do CTA "MCP" mais a de verificar com o `repo-vetter`. Zero travessão.
Dificuldades que o agente achou na skill, **corrigidas depois**: (a) a frase da Meta AI saía truncada em 90 caracteres, (b) o `renumber` não pegava "Seção 9" com maiúscula, (c) o `renumber` acusava como referência interna uma citação a outro documento (`base-oficial.md, seção 5`), (d) a regra de mover temas acima de 400 linhas conflitava com a decisão do usuário de mantê-los. As correções (a) a (c) têm teste unitário novo (9 testes no total) e (d) virou "avisar o usuário, não mover".

## Limites

Um modelo (sonnet), 1 execução, Reel fictício escrito por quem escreveu a skill. O texto do Reel novo é inventado: não mede como a skill lida com texto real bagunçado de Reels novos.
