# Casos de teste: skill-inventory

Execução: 2026-12-02, nesta máquina. Cada caso diz como foi executado.

## Caso 1: testes unitários com dados sintéticos

Como: `python3 -I -m unittest discover -s skills/skill-inventory/tests` (script real).
Cobre: frontmatter com bloco dobrado, lista e aspas, frontmatter ausente, skill boa sem aviso, palavra reservada, descrição fraca, longa e com tags XML, limite exato de 500 linhas, par de descrições quase iguais conflitando e par distinto não, descoberta por `installed_plugins.json` sem repetir versão antiga do cache nem o mesmo `installPath` registrado duas vezes.
Resultado: **8 testes, todos OK**.

## Caso 2: execução real sobre as skills instaladas

Como: `python3 -I skills/skill-inventory/scripts/inventory.py --root skills --out SKILLS.md` (script real, dados reais).
Primeira execução: 459 skills. O relatório mostrou o mesmo plugin `ruflo-swarm` repetido 13 vezes: defeito do inventário, que contava o mesmo `installPath` registrado por vários projetos. Corrigido e coberto pelo caso 1.
Segunda execução: **430 skills, 68 com aviso** (38 com corpo de 500 linhas ou mais, 30 com descrição fraca, 1 com palavra reservada, `claude-md-improver`), 18 pares de gatilho parecido, em 0,4 s.
Achados úteis: `ecc:skill-stocktake` já cobre auditoria de qualidade, então este inventário delega essa parte. Pares como `ig-plan` e `li-plan` (0,84) são famílias planejadas, não defeito.

## Caso 3: conflito de gatilho das skills novas deste projeto

Como: `inventory.py --root skills` (script real) em 2026-12-07, com as 9 skills novas.
Resultado: **440 skills no total. As 9 novas ficaram com zero avisos e zero conflito de gatilho** com as outras 431 (instaladas e do repo). Os 68 avisos que restam são de skills antigas (descrição fraca e corpo de 500 linhas ou mais), os mesmos de antes.
