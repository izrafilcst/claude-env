"""Testes de flags() com dados sintéticos. Rodar: python3 -m unittest discover -s skills/repo-vetter/tests"""
import datetime as dt
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from repo_meta import days_since, flags  # noqa: E402

HOJE = dt.date(2026, 12, 2)


def repo(**kw):
    base = {"archived": False, "fork": False, "license": {"spdx_id": "MIT"},
            "created_at": "2023-01-01T00:00:00Z", "pushed_at": "2026-11-20T00:00:00Z",
            "stargazers_count": 500}
    return {**base, **kw}


OWNER_ANTIGO = {"created_at": "2018-05-05T00:00:00Z", "public_repos": 40}


class FlagsTest(unittest.TestCase):
    def test_repo_saudavel_nao_gera_flag(self):
        self.assertEqual(flags(repo(), OWNER_ANTIGO, HOJE), [])

    def test_repo_novo_com_muitas_estrelas_e_owner_novo_sem_licenca(self):
        m = repo(created_at="2026-06-01T00:00:00Z", stargazers_count=38_000, license=None)
        o = {"created_at": "2026-03-01T00:00:00Z", "public_repos": 2}
        self.assertEqual(flags(m, o, HOJE), ["sem-licenca-clara", "novo+muitas-estrelas", "owner<1ano"])

    def test_parado_respeita_o_limite_de_180_dias(self):
        limite = HOJE - dt.timedelta(days=180)
        self.assertNotIn("parado>180d", flags(repo(pushed_at=f"{limite}T00:00:00Z"), OWNER_ANTIGO, HOJE))
        passou = HOJE - dt.timedelta(days=181)
        self.assertIn("parado>180d", flags(repo(pushed_at=f"{passou}T00:00:00Z"), OWNER_ANTIGO, HOJE))

    def test_arquivado_fork_e_licenca_noassertion(self):
        m = repo(archived=True, fork=True, license={"spdx_id": "NOASSERTION"})
        self.assertEqual(flags(m, OWNER_ANTIGO, HOJE), ["arquivado", "fork", "sem-licenca-clara"])

    def test_estrelas_altas_em_repo_antigo_nao_geram_flag(self):
        self.assertEqual(flags(repo(stargazers_count=200_000), OWNER_ANTIGO, HOJE), [])

    def test_owner_ausente_nao_quebra(self):
        self.assertEqual(flags(repo(), None, HOJE), [])

    def test_days_since_aceita_sufixo_z(self):
        self.assertEqual(days_since("2026-11-30T23:59:59Z", HOJE), 2)


if __name__ == "__main__":
    unittest.main()
