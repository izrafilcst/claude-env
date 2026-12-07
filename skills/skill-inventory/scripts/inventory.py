#!/usr/bin/env python3
"""Inventário de skills do Claude Code. Somente leitura local, só stdlib, sem rede.

Varre .claude/skills do projeto, ~/.claude/skills e os plugins listados em
installed_plugins.json (não o cache inteiro, que repete versões). Gera um relatório
Markdown com nome, origem, descrição, tamanho, última modificação, avisos e
conflitos de gatilho (descrições muito parecidas).

Uso: inventory.py [--claude-dir ~/.claude] [--project DIR] [--root DIR ...] [--out SKILLS.md]
"""
import argparse
import datetime as dt
import itertools
import json
import re
import sys
from pathlib import Path

# Limites da doc oficial (knowledge/guias/base-oficial.md) e heurísticas.
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
RESERVED = ("anthropic", "claude")
MAX_DESC = 1024
MAX_BODY_LINES = 500
MIN_DESC = 40
CONFLICT_JACCARD = 0.5
WHEN = ("use when", "use this", "use para", "use sempre", "usar quando", "when ", "quando ", "sempre que", "trigger")
STOP = set("""this that with from your have will when what which their about into only them then than also
para como mais uma uns umas pelo pela dos das com que por não sua seu ele ela isso esta este essa esse
skill skills use used using quando when the and for are you not can all any one""".split())


def parse_frontmatter(text):
    """({campo: str|list}, linhas_do_corpo) ou (None, total_de_linhas) se não houver frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, len(lines)
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None, len(lines)
    meta, i = {}, 1
    while i < end:
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        key, val = m.group(1), m.group(2).strip()
        block = []
        j = i + 1
        while j < end and (not lines[j].strip() or lines[j][:1] in " \t" or lines[j].startswith("- ")):
            block.append(lines[j])
            j += 1
        if val in (">", ">-", "|", "|-"):
            parts = [b.strip() for b in block if b.strip()]
            meta[key] = (" " if val.startswith(">") else "\n").join(parts)
        elif not val and block and all(b.strip().startswith("- ") or not b.strip() for b in block):
            meta[key] = [b.strip()[2:].strip() for b in block if b.strip()]
        else:
            meta[key] = val.strip("\"'")
            j = i + 1
        i = j
    return meta, len(lines) - end - 1


def tokens(desc):
    return {w for w in re.findall(r"[a-zà-ú0-9]{4,}", desc.lower()) if w not in STOP}


def check(name, folder, desc, body_lines):
    """Lista de avisos para uma skill."""
    w = []
    if not NAME_RE.match(name):
        w.append("name-invalido")
    if any(r in name for r in RESERVED):
        w.append("palavra-reservada")
    if name != folder:
        w.append("name-difere-da-pasta")
    if not desc:
        w.append("sem-descricao")
    else:
        if len(desc) > MAX_DESC:
            w.append(f"descricao>{MAX_DESC}")
        if len(desc) < MIN_DESC or not any(k in desc.lower() for k in WHEN):
            w.append("descricao-fraca")
        if re.search(r"</?[a-zA-Z][^>]*>", desc):
            w.append("tags-xml")
    if body_lines >= MAX_BODY_LINES:
        w.append(f"corpo>={MAX_BODY_LINES}-linhas")
    return w


def conflicts(skills, threshold=CONFLICT_JACCARD):
    """Pares de skills com descrições parecidas (Jaccard dos termos), do mais ao menos parecido."""
    toks = [(s, tokens(s["desc"])) for s in skills if s["desc"]]
    out = []
    for (a, ta), (b, tb) in itertools.combinations(toks, 2):
        if a["name"] == b["name"] or not ta or not tb:
            continue
        j = len(ta & tb) / len(ta | tb)
        if j >= threshold:
            out.append((round(j, 2), a, b))
    return sorted(out, key=lambda x: -x[0])


def read_skill(skill_md, origem):
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    meta, body_lines = parse_frontmatter(text)
    folder = skill_md.parent.name
    st = skill_md.stat()
    base = {"origem": origem, "path": str(skill_md), "folder": folder,
            "bytes": st.st_size, "linhas": len(text.splitlines()),
            "mtime": dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")}
    if meta is None:
        return {**base, "name": folder, "desc": "", "avisos": ["frontmatter-ausente"]}
    name = str(meta.get("name") or folder)
    desc = meta.get("description", "")
    desc = " ".join(desc) if isinstance(desc, list) else str(desc)
    return {**base, "name": name, "desc": desc.strip(), "avisos": check(name, folder, desc.strip(), body_lines)}


def discover(claude_dir, project=None, roots=()):
    found = []

    def scan(base, origem):
        if base.is_dir():
            found.extend(read_skill(p, origem) for p in sorted(base.glob("*/SKILL.md")))

    if project:
        scan(Path(project) / ".claude" / "skills", "projeto")
    scan(claude_dir / "skills", "usuario")
    reg = claude_dir / "plugins" / "installed_plugins.json"
    if reg.is_file():
        seen = set()  # o mesmo plugin pode estar registrado por vários projetos com o mesmo installPath
        for plugin, installs in json.loads(reg.read_text()).get("plugins", {}).items():
            for inst in installs:
                path = inst.get("installPath", "")
                if path and path not in seen:
                    seen.add(path)
                    scan(Path(path) / "skills", f"plugin:{plugin.split('@')[0]}")
    for r in roots:
        scan(Path(r), f"raiz:{Path(r).name}")
    return found


def report(skills, today):
    n_aviso = sum(1 for s in skills if s["avisos"])
    out = [f"# SKILLS: inventário ({today})", "",
           f"{len(skills)} skills, {n_aviso} com aviso. Gerado por `skills/skill-inventory/scripts/inventory.py` (somente leitura).", ""]
    out += ["| nome | origem | linhas | modificada | avisos | descrição |", "|---|---|---|---|---|---|"]
    for s in sorted(skills, key=lambda x: (x["origem"], x["name"])):
        d = s["desc"].replace("|", "/")
        out.append(f"| {s['name']} | {s['origem']} | {s['linhas']} | {s['mtime']} | {', '.join(s['avisos']) or '-'} | {d[:80]}{'...' if len(d) > 80 else ''} |")
    out += ["", "## Conflitos de gatilho (descrições parecidas)", ""]
    cf = conflicts(skills)
    out += [f"- {j}: `{a['name']}` ({a['origem']}) e `{b['name']}` ({b['origem']})" for j, a, b in cf[:40]] or ["- nenhum"]
    if len(cf) > 40:
        out.append(f"- ... e mais {len(cf) - 40} pares")
    dup = {}
    for s in skills:
        dup.setdefault(s["name"], []).append(s["origem"])
    out += ["", "## Nomes duplicados em origens diferentes", ""]
    out += [f"- `{n}`: {', '.join(o)}" for n, o in sorted(dup.items()) if len(o) > 1] or ["- nenhum"]
    return "\n".join(out) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--claude-dir", type=Path, default=Path.home() / ".claude")
    p.add_argument("--project", default=".")
    p.add_argument("--root", action="append", default=[], help="pasta com <skill>/SKILL.md (repetível)")
    p.add_argument("--out", type=Path, help="grava aqui em vez de imprimir")
    a = p.parse_args()
    text = report(discover(a.claude_dir, a.project, a.root), dt.date.today().isoformat())
    if a.out:
        a.out.write_text(text, encoding="utf-8")
        print(f"gravado em {a.out}", file=sys.stderr)
    else:
        print(text)


if __name__ == "__main__":
    main()
