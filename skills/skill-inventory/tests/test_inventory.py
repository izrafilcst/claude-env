"""Testes do inventário com dados sintéticos. Rodar: python3 -m unittest discover -s skills/skill-inventory/tests"""
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from inventory import check, conflicts, discover, parse_frontmatter  # noqa: E402

BOM = "Use quando o usuário pedir uma auditoria de segurança do código antes do deploy."


class ParseTest(unittest.TestCase):
    def test_bloco_dobrado_lista_e_aspas(self):
        txt = ("---\nname: exemplo\ndescription: >\n  Primeira linha.\n  Segunda linha.\n"
               "allowed-tools:\n  - Bash\n  - Read\nlicense: \"MIT\"\n---\n\ncorpo\nlinha 2\n")
        meta, corpo = parse_frontmatter(txt)
        self.assertEqual(meta["description"], "Primeira linha. Segunda linha.")
        self.assertEqual(meta["allowed-tools"], ["Bash", "Read"])
        self.assertEqual(meta["license"], "MIT")
        self.assertEqual(corpo, 3)

    def test_sem_frontmatter(self):
        meta, _ = parse_frontmatter("# só um título\ntexto")
        self.assertIsNone(meta)


class CheckTest(unittest.TestCase):
    def test_skill_boa_nao_gera_aviso(self):
        self.assertEqual(check("auditoria-seguranca", "auditoria-seguranca", BOM, 80), [])

    def test_palavra_reservada_e_nome_diferente_da_pasta(self):
        w = check("claude-helper", "helper", BOM, 10)
        self.assertIn("palavra-reservada", w)
        self.assertIn("name-difere-da-pasta", w)

    def test_descricao_fraca_longa_e_tags_xml(self):
        self.assertIn("descricao-fraca", check("x", "x", "Faz coisas.", 1))
        self.assertIn("descricao>1024", check("x", "x", "use when " + "a" * 1100, 1))
        self.assertIn("tags-xml", check("x", "x", "Use quando houver <b>negrito</b> no texto de entrada.", 1))

    def test_corpo_no_limite_de_500_linhas(self):
        self.assertIn("corpo>=500-linhas", check("x", "x", BOM, 500))
        self.assertNotIn("corpo>=500-linhas", check("x", "x", BOM, 499))


class ConflitoTest(unittest.TestCase):
    def sk(self, name, desc):
        return {"name": name, "origem": "t", "desc": desc}

    def test_descricoes_quase_iguais_conflitam_e_distintas_nao(self):
        a = self.sk("seo-audit", "Auditoria de SEO técnico com dados estruturados e velocidade de página")
        b = self.sk("seo-check", "Auditoria de SEO técnico com dados estruturados e velocidade de página inicial")
        c = self.sk("bot-trading", "Backtest de estratégias financeiras com custos dobrados e teste em crises")
        pares = conflicts([a, b, c])
        self.assertEqual([(p[1]["name"], p[2]["name"]) for p in pares], [("seo-audit", "seo-check")])


class DiscoverTest(unittest.TestCase):
    def test_usuario_e_plugin_pelo_registro_sem_duplicar_cache(self):
        with tempfile.TemporaryDirectory() as t:
            cd = pathlib.Path(t)
            (cd / "skills" / "minha").mkdir(parents=True)
            (cd / "skills" / "minha" / "SKILL.md").write_text(f"---\nname: minha\ndescription: {BOM}\n---\ncorpo\n")
            inst = cd / "cache" / "p" / "1.0"
            (inst / "skills" / "dele").mkdir(parents=True)
            (inst / "skills" / "dele" / "SKILL.md").write_text(f"---\nname: dele\ndescription: {BOM}\n---\ncorpo\n")
            old = cd / "cache" / "p" / "0.9" / "skills" / "dele"  # versão antiga: não deve entrar
            old.mkdir(parents=True)
            (old / "SKILL.md").write_text(f"---\nname: dele\ndescription: {BOM}\n---\n")
            (cd / "plugins").mkdir()
            (cd / "plugins" / "installed_plugins.json").write_text(
                # o mesmo installPath registrado 2 vezes (escopos ou projetos diferentes) conta uma só
                json.dumps({"version": 2, "plugins": {"p@mkt": [{"installPath": str(inst)}, {"installPath": str(inst)}]}}))
            nomes = sorted((s["name"], s["origem"]) for s in discover(cd))
            self.assertEqual(nomes, [("dele", "plugin:p"), ("minha", "usuario")])


if __name__ == "__main__":
    unittest.main()
