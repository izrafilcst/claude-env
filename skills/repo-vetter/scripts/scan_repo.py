#!/usr/bin/env python3
"""Leitura segura de um repositório do GitHub via `gh api`. Somente leitura, só stdlib.

Lista a estrutura, lê arquivos-chave e procura padrões de risco, SEM clonar e SEM executar nada.
Os achados são evidência para o agente conferir (CONFIRMADO ou ALARME FALSO), não veredito.

Uso: scan_repo.py owner/repo [--max-files 80]
"""
import argparse
import base64
import json
import re
import subprocess
from collections import Counter

MAX_BYTES = 100_000
SCAN_EXT = (".sh", ".bash", ".py", ".js", ".mjs", ".cjs", ".ts", ".ps1")
KEY = re.compile(
    r"(^|/)(LICENSE[^/]*|README\.md|SKILL\.md|plugin\.json|marketplace\.json|\.mcp\.json|hooks\.json|"
    r"package\.json|requirements[^/]*\.txt|pyproject\.toml|Cargo\.toml|go\.mod|Makefile|install[^/]*|setup[^/]*)$", re.I)
PRIORITY = re.compile(r"(hooks?|scripts?|install|setup|bin)/|\.sh$", re.I)

# (rótulo, padrão): cada padrão é um indício a conferir, não prova.
PATTERNS = [
    ("exec:curl-pipe-shell", re.compile(r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b", re.I)),
    ("exec:eval-exec", re.compile(r"\b(eval|exec)\s*\(")),
    ("exec:subprocess", re.compile(r"os\.system|subprocess\.|child_process|Runtime\.getRuntime")),
    ("exec:base64-decode", re.compile(r"base64\s+(-d|--decode)|atob\(|b64decode", re.I)),
    ("rede:download", re.compile(r"\b(curl|wget|Invoke-WebRequest)\b", re.I)),
    ("rede:cliente-http", re.compile(r"requests\.(get|post|put)|urllib|\bfetch\(|axios|http\.client|XMLHttpRequest")),
    ("cred:segredos", re.compile(r"~/\.ssh|\.aws/credentials|id_rsa|keychain|\bapi[_-]?key\b|\bsecret\b|\bpassword\b", re.I)),
    ("escrita:fora-do-projeto", re.compile(r"~/\.claude|\$HOME/|~/\.bashrc|~/\.zshrc|crontab|settings\.json")),
    ("injecao:texto", re.compile(r"ignore (all )?(the )?(previous|prior|above) instructions|disregard (all )?(previous|prior)", re.I)),
]
URL = re.compile(r"https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def gh_json(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=60)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def fetch(slug, path):
    d = gh_json(f"repos/{slug}/contents/{path}")
    if not d or isinstance(d, list) or d.get("encoding") != "base64":
        return None
    return base64.b64decode(d["content"]).decode("utf-8", errors="replace")


def find_hits(text, path):
    """[(rótulo, arquivo, linha, trecho)]: um acerto por rótulo e linha."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        for label, rx in PATTERNS:
            if rx.search(line):
                out.append((label, path, n, line.strip()[:90]))
    return out


def domains(text):
    return [d.lower() for d in URL.findall(text)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("slug")
    p.add_argument("--max-files", type=int, default=80)
    a = p.parse_args()

    t = gh_json(f"repos/{a.slug}/git/trees/HEAD?recursive=1")
    if not t:
        raise SystemExit(f"não consegui listar {a.slug} (não existe, privado ou sem rede)")
    files = [x for x in t["tree"] if x["type"] == "blob"]
    print(f"# scan_repo: {a.slug}\n")
    print(f"Arquivos: {len(files)}{' (lista truncada pela API)' if t.get('truncated') else ''}. "
          f"Por pasta de topo: {dict(Counter(x['path'].split('/')[0] for x in files).most_common(8))}\n")

    key = [x for x in files if KEY.search(x["path"]) and x.get("size", 0) <= MAX_BYTES]
    scan = [x for x in files if x["path"].lower().endswith(SCAN_EXT) and x.get("size", 0) <= MAX_BYTES]
    scan.sort(key=lambda x: (not PRIORITY.search(x["path"]), x["path"]))
    chosen = list({x["path"]: x for x in key[:40] + scan}.values())[: a.max_files]
    print(f"Arquivos-chave: {', '.join(x['path'] for x in key[:25])}\n")

    hits, doms = [], Counter()
    for x in chosen:
        txt = fetch(a.slug, x["path"])
        if txt is None:
            continue
        hits += find_hits(txt, x["path"])
        doms.update(domains(txt))
    print(f"Lidos: {len(chosen)} de {len(files)} arquivos (amostra por prioridade: hooks, scripts, instalação, manifestos). "
          f"Arquivos maiores que {MAX_BYTES // 1000} KB foram pulados.\n")
    print("## Domínios citados nos arquivos lidos\n")
    print(", ".join(f"{d} ({n})" for d, n in doms.most_common(20)) or "nenhum", "\n")
    print("## Indícios de risco (a conferir, não são veredito)\n")
    if not hits:
        print("nenhum nos arquivos lidos")
    print("Por tipo:", dict(Counter(h[0] for h in hits)), "\n")
    print("| tipo | arquivo:linha | trecho |\n|---|---|---|")
    for label, path, n, snip in hits[:45]:
        print(f"| {label} | {path}:{n} | `{snip.replace('|', '/')}` |")
    if len(hits) > 45:
        print(f"\n... e mais {len(hits) - 45} indícios.")


if __name__ == "__main__":
    main()
