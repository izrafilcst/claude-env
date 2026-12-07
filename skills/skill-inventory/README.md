# skill-inventory

Gera `SKILLS.md`: inventário das skills do usuário, do projeto e dos plugins instalados, com tamanho, data, avisos e conflitos de gatilho.

- Só lê arquivos locais. Sem rede e sem executar nada das skills.
- Rodar: `python3 skills/skill-inventory/scripts/inventory.py --root skills --out SKILLS.md`
- Testar: `python3 -I -m unittest discover -s skills/skill-inventory/tests`
- Casos de teste e resultados reais: `tests/CASOS.md`
- Instalar: copiar a pasta para `.claude/skills/` do projeto. Instalação global só com aprovação do usuário.
- Delegações: roteamento fica com `skill-router`, qualidade de conteúdo com `ecc:skill-stocktake`.
