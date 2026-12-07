"""Testes do ingest.py com dados sintéticos. Rodar: python3 -m unittest discover -s skills/ingest-reel/tests"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from ingest import analyze, extract, renumber_report, split_reels, temas  # noqa: E402

RAW = """Esse é do @ana.dev - *"Skill que faz X"*
Repo: `ana/skill-x` e site `skillx.dev`. Veja `main.py` e `findings.json`.
Instale com `claude mcp add x -- npx -y x-mcp`.
Comentar *"LINKS"* para receber.
Quer que eu te monte o prompt?Não consigo baixar o áudio do Reels.
> *"20 Principles for Building Better Apps"*
1. Algo
"""

CLAUDE_MD = """# Base

## 0. Como usar este arquivo
texto

## 1. Psicologia de produto
Fonte: @outra, Reel "20 Principles for Building Better Apps". Status: [NÃO VERIFICADO]

## 2. Outro tema
Fonte: @ana.dev, Reel "Skill que faz X".

## 3. Índice de repositórios e ferramentas
| ana/skill-x | skill | 2 |
| novo/outro-repo | skill | 9 |

```
## N. <Título do tema>
```
"""


class SplitTest(unittest.TestCase):
    def test_cabecalho_e_disclaimer_colado_abrem_blocos(self):
        r = split_reels(RAW)
        self.assertEqual([x["handle"] for x in r], ["@ana.dev", "?"])
        self.assertEqual(r[0]["titulo"], "Skill que faz X")
        self.assertEqual(r[1]["titulo"], "20 Principles for Building Better Apps")


class ExtractTest(unittest.TestCase):
    def test_repo_link_comando_cta_e_meta_ai(self):
        info = extract("\n".join(split_reels(RAW)[0]["linhas"]))
        self.assertEqual(info["repos"], ["ana/skill-x"])
        self.assertEqual(info["links"], ["skillx.dev"])          # main.py e findings.json não são links
        self.assertEqual(info["comandos"], ["claude mcp add x -- npx -y x-mcp"])
        self.assertEqual(info["ctas"], ["LINKS"])
        self.assertEqual(len(info["meta_ai"]), 1)

    def test_url_do_github_vira_slug(self):
        self.assertEqual(extract("OBS: `github.com/royshil/obs-mcp`")["repos"], ["royshil/obs-mcp"])


class DuplicataTest(unittest.TestCase):
    def test_por_perfil_e_por_titulo(self):
        a = analyze(RAW, CLAUDE_MD)
        self.assertEqual(a[0]["duplicata_de"]["secao"], "Outro tema")          # pelo @perfil
        self.assertEqual(a[1]["duplicata_de"]["secao"], "Psicologia de produto")  # só pelo título

    def test_indice_nao_conta_como_tema(self):
        raw = "Esse é do @novo.perfil - *Algo inédito aqui*\nRepo `novo/outro-repo`.\n"
        self.assertIsNone(analyze(raw, CLAUDE_MD)[0]["duplicata_de"])         # o slug só aparece no índice

    def test_temas_ignora_bloco_de_codigo_e_secoes_de_indice(self):
        self.assertEqual([t for t, _ in temas(CLAUDE_MD)], ["Psicologia de produto", "Outro tema"])


class RenumberTest(unittest.TestCase):
    def test_numeracao_sequencial_ignora_codigo_e_lista_referencias(self):
        md = "## 0. A\n## 3. B\nveja a seção 3.\n```\n## 9. no código\n```\n## 7. C\n"
        r = renumber_report(md)
        self.assertEqual([(s["antigo"], s["novo"]) for s in r["secoes"]], [(0, 0), (3, 1), (7, 2)])
        self.assertEqual(r["linhas_com_referencia_por_numero"], [3])

    def test_seccao_com_maiuscula_conta_e_referencia_a_outro_documento_nao(self):
        md = "## 0. A\nSeção 9: princípios.\nveja `base-oficial.md`, seção 5.\nveja `base-oficial.md, seção 5`.\n"
        self.assertEqual(renumber_report(md)["linhas_com_referencia_por_numero"], [2])


class MetaAiTest(unittest.TestCase):
    def test_frase_longa_da_meta_ai_nao_e_truncada_em_90_caracteres(self):
        frase = "Quer que eu te monte o comando de instalação de todos os 3 MCPs de uma vez pra colar no Claude Code agora?"
        self.assertGreater(len(frase), 90)
        self.assertEqual(extract(frase)["meta_ai"], [frase])


if __name__ == "__main__":
    unittest.main()
