#!/usr/bin/env python3
"""Analisa texto cru de Reels resumidos pela Meta AI. Somente leitura, só stdlib, sem rede.

Uso:
  ingest.py analyze RAW.txt --claude-md CLAUDE.md   # JSON com um item por Reel
  ingest.py renumber CLAUDE.md                      # só diz como renumerar os '## N.' e onde há 'seção N' no texto

Não escreve no CLAUDE.md. Quem escreve a seção nova é o agente, pelo template do próprio arquivo.
"""
import json
import re
import sys
from pathlib import Path

HEADER = re.compile(r"^\s*Esse é do\s+@([\w.]+)\s*[-–:]\s*(.+?)\s*$")
DISCLAIMER = "Não consigo baixar o áudio"
TRAILER = re.compile(r"^\s*(Quer que eu|Me fala qual|Se você quiser a transcrição|Não consigo baixar o áudio)", re.I)
SLUG = re.compile(r"^[A-Za-z0-9][\w.-]*/[A-Za-z0-9][\w.-]*$")      # owner/repo: o owner não tem ponto
LINK = re.compile(r"^(https?://)?[\w-]+(\.[\w-]+)*\.[a-z]{2,}(/\S*)?$", re.I)
COMMAND = ("claude ", "npx ", "npm ", "pip ", "pipx ", "git ", "brew ", "cargo ")
ARQUIVO = {"json", "md", "py", "js", "ts", "env", "yml", "yaml", "txt", "sh", "toml", "lock"}  # 'main.py' não é link
# Seções que listam tudo e por isso não servem para detectar duplicata de tema.
NAO_TEMA = ("Como usar", "Princípios", "Índice", "Pendências", "Como acrescentar", "Registro")


def _titulo(raw):
    quoted = re.search(r"[\"“]([^\"”]{6,})[\"”]", raw)
    return (quoted.group(1) if quoted else raw).replace("*", "").strip()


def split_reels(text):
    """Um item por Reel: handle, titulo, linhas. O disclaimer da Meta AI também abre bloco."""
    text = re.sub(r"(?<=\S)(" + DISCLAIMER + ")", r"\n\1", text)
    reels, cur = [], None
    for line in text.splitlines():
        m = HEADER.match(line)
        if m or line.startswith(DISCLAIMER):
            if cur:
                reels.append(cur)
            cur = {"handle": f"@{m.group(1)}" if m else "?", "titulo": _titulo(m.group(2)) if m else "", "linhas": []}
            if m:
                continue
        if cur is None:
            cur = {"handle": "?", "titulo": "", "linhas": []}
        cur["linhas"].append(line)
    if cur:
        reels.append(cur)
    for r in reels:
        r["titulo"] = r["titulo"] or _titulo("\n".join(r["linhas"]))
    return reels


def extract(body):
    """Repos, links, comandos, CTAs e linhas da Meta AI de um bloco de texto."""
    repos, links, comandos = [], [], []
    for tok in re.findall(r"`([^`\n]+)`", body):
        tok = tok.strip()
        gh = re.match(r"^(?:https?://)?github\.com/([\w.-]+/[\w.-]+)/?$", tok)
        if gh:
            repos.append(gh.group(1))
        elif tok.startswith(COMMAND):
            comandos.append(tok)
        elif SLUG.match(tok):
            repos.append(tok)
        elif LINK.match(tok) and tok.rsplit(".", 1)[-1].lower() not in ARQUIVO:
            links.append(tok)
    comandos += [m.strip() for m in re.findall(r"^\s*(claude \w[^\n]*)$", body, re.M) if m.strip() not in comandos]
    ctas = re.findall(r"(?i:comentar)\s+\*?[\"“]?([A-Z]{2,})", body)  # flag só na 1ª palavra: 'comentar sobre' não é CTA
    meta = [l.strip()[:400] for l in body.splitlines() if TRAILER.match(l)]  # a frase inteira: o agente precisa dela
    dedup = lambda xs: list(dict.fromkeys(xs))
    return {"repos": dedup(repos), "links": dedup(links), "comandos": dedup(comandos), "ctas": dedup(ctas), "meta_ai": meta}


def temas(claude_md_text):
    """[(titulo, texto)] das seções de tema, ignorando blocos de código e as seções de índice."""
    out, cur, fence = [], None, False
    for line in claude_md_text.splitlines():
        if line.startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"^## (?:\d+\.|N\.)\s*(.+)$", line)
        if m:
            cur = [m.group(1).strip(), []]
            out.append(cur)
        elif cur is not None:
            cur[1].append(line)
    return [(t, "\n".join(b)) for t, b in out if not t.startswith(NAO_TEMA)]


def duplicata(reel, info, secoes):
    """Título da seção que já cobre o Reel (mesmo @perfil, mesmo título do Reel ou mesmo repositório), ou None."""
    for titulo, texto in secoes:
        low = texto.lower()
        if reel["handle"] != "?" and reel["handle"].lower() in low:
            return {"secao": titulo, "motivo": f"perfil {reel['handle']}"}
        if len(reel["titulo"]) >= 12 and reel["titulo"].lower() in low:
            return {"secao": titulo, "motivo": f"título \"{reel['titulo'][:40]}\""}
        for s in info["repos"]:
            if s.lower() in low:
                return {"secao": titulo, "motivo": f"repositório {s}"}
    return None


def analyze(raw_text, claude_md_text):
    secoes = temas(claude_md_text)
    out = []
    for r in split_reels(raw_text):
        info = extract("\n".join(r["linhas"]))
        out.append({"handle": r["handle"], "titulo": r["titulo"], **info, "duplicata_de": duplicata(r, info, secoes)})
    return out


def renumber_report(md):
    """Números novos para os '## N.' (fora de blocos de código) e linhas com 'seção N' no texto."""
    novos, fence, n = [], False, 0
    for i, line in enumerate(md.splitlines(), 1):
        if line.startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"^## (\d+)\. (.+)$", line)
        if m:
            novos.append({"linha": i, "antigo": int(m.group(1)), "novo": n, "titulo": m.group(2)})
            n += 1
    # 'Seção 9' com maiúscula conta; 'arquivo.md, seção 5' é de outro documento e não conta
    refs = [i for i, l in enumerate(md.splitlines(), 1)
            if re.search(r"\bseç(?:ão|ões) \d+", l, re.I) and not re.search(r"\.md`?,?\s+seç", l, re.I)]
    return {"secoes": novos, "linhas_com_referencia_por_numero": refs}


def main(argv):
    if len(argv) >= 3 and argv[0] == "analyze" and "--claude-md" in argv:
        raw = Path(argv[1]).read_text(encoding="utf-8")
        cm = Path(argv[argv.index("--claude-md") + 1]).read_text(encoding="utf-8")
        print(json.dumps(analyze(raw, cm), ensure_ascii=False, indent=2))
    elif len(argv) == 2 and argv[0] == "renumber":
        print(json.dumps(renumber_report(Path(argv[1]).read_text(encoding="utf-8")), ensure_ascii=False, indent=2))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
