#!/usr/bin/env python3
"""Metadados públicos de repositórios GitHub via `gh api`. Somente leitura, só stdlib.

Uso:
  repo_meta.py [--json] [--today AAAA-MM-DD] owner/repo [owner/repo ...]
  repo_meta.py "?termo"     # arg com '?' lista os 3 repos mais estrelados com esse nome

Não clona nem executa nada do repositório. Os flags são heurísticas de triagem,
nunca prova: servem para decidir onde olhar com mais atenção.
"""
import argparse
import datetime as dt
import json
import subprocess

# Limites das heurísticas (ajuste aqui, em um só lugar).
IDLE_DAYS = 180          # sem push há mais que isso => parado
YOUNG_REPO_DAYS = 365    # repo mais novo que isso...
MANY_STARS = 10_000      # ...com tantas estrelas => conferir de onde vieram
YOUNG_OWNER_DAYS = 365   # conta do owner mais nova que isso => owner novo


def gh(*args):
    """JSON de `gh ...` ou None (404, sem rede, sem gh)."""
    try:
        r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def days_since(iso, today):
    return (today - dt.datetime.fromisoformat(iso.replace("Z", "+00:00")).date()).days


def flags(meta, owner, today):
    """Sinais de triagem a partir do JSON de repos/<o>/<r> e users/<o>."""
    out = []
    if meta.get("archived"):
        out.append("arquivado")
    if meta.get("fork"):
        out.append("fork")
    if (meta.get("license") or {}).get("spdx_id") in (None, "", "NOASSERTION"):
        out.append("sem-licenca-clara")
    if days_since(meta["pushed_at"], today) > IDLE_DAYS:
        out.append(f"parado>{IDLE_DAYS}d")
    if days_since(meta["created_at"], today) < YOUNG_REPO_DAYS and meta["stargazers_count"] >= MANY_STARS:
        out.append("novo+muitas-estrelas")
    if owner and days_since(owner["created_at"], today) < YOUNG_OWNER_DAYS:
        out.append("owner<1ano")
    return out


def inspect(slug, today):
    """Dict com o resultado de um slug, ou {'slug', 'existe': False}."""
    meta = gh("api", f"repos/{slug}")
    if not meta:
        return {"slug": slug, "existe": False}
    owner = gh("api", f"users/{meta['owner']['login']}")
    rel = gh("api", f"repos/{slug}/releases/latest")
    f = flags(meta, owner, today)
    if meta["full_name"].lower() != slug.lower():
        f.insert(0, "renomeado")
    return {
        "slug": slug,
        "existe": True,
        "canonico": meta["full_name"],
        "estrelas": meta["stargazers_count"],
        "licenca": (meta.get("license") or {}).get("spdx_id") or "nenhuma",
        "criado": meta["created_at"][:10],
        "ultimo_push": meta["pushed_at"][:10],
        "release": f"{rel['tag_name']} ({rel['published_at'][:10]})" if rel else "sem release",
        "homepage": meta.get("homepage") or "",
        "owner_conta": owner["created_at"][:10] if owner else "?",
        "owner_repos": owner["public_repos"] if owner else "?",
        "flags": f,
    }


def milhar(n):
    return f"{n:,}".replace(",", ".")


def row(d):
    if not d["existe"]:
        return f"| {d['slug']} | NÃO EXISTE | | | | | | |"
    fl = ", ".join(d["flags"]) or "nenhum"
    return (f"| {d['slug']} | {d['canonico']} | {milhar(d['estrelas'])} | {d['licenca']} | {d['criado']} "
            f"| {d['ultimo_push']} | {d['release']} | {fl} |")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("slugs", nargs="+", help="owner/repo, ou ?termo para buscar")
    p.add_argument("--json", action="store_true", help="uma linha JSON por repo")
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help="data de referência")
    a = p.parse_args()

    results = []
    for s in a.slugs:
        if s.startswith("?"):
            for c in gh("search", "repos", s[1:], "--sort", "stars", "--limit", "3",
                        "--json", "fullName,stargazersCount,createdAt") or []:
                print(f"busca '{s[1:]}': {c['fullName']}  {milhar(c['stargazersCount'])} estrelas  criado {c['createdAt'][:10]}")
        else:
            results.append(inspect(s, a.today))
    if a.json:
        for d in results:
            print(json.dumps(d, ensure_ascii=False))
        return
    print("| slug citado | repo canônico | estrelas | licença | criado | último push | release | flags |")
    print("|---|---|---|---|---|---|---|---|")
    for d in results:
        print(row(d))


if __name__ == "__main__":
    main()
