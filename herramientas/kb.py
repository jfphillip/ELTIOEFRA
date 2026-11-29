#!/usr/bin/env python3
"""Knowledge base of the repo: search it, list it and validate it without loading every file.

usage:
  kb.py buscar PALABRA [PALABRA ...]     lines that match every word, with file, section and confidence
  kb.py lista [--tipo T]                 every knowledge entry (from the front matter) — T: hecho|observacion|hipotesis|preferencia
  kb.py validar                          every file under knowledge/ and learning/ has valid front matter,
                                         and every link in knowledge/INDEX.md exists (exit 1 on errors)

Every knowledge file starts with a front matter block:
---
titulo: ...
tipo: hecho | observacion | hipotesis | preferencia | protocolo | registro
confianza: alta | media | baja
fuente: where it comes from (client note, QA measurement, project, external link)
actualizado: AAAA-MM-DD
---
"""
import os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = ["knowledge", "learning"]
TIPOS = {"hecho", "observacion", "hipotesis", "preferencia", "protocolo", "registro"}
CONF = {"alta", "media", "baja"}
REQ = ["titulo", "tipo", "confianza", "fuente", "actualizado"]


def norm(s):
    return unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()


def files():
    for d in DIRS:
        for base, _, fs in os.walk(os.path.join(ROOT, d)):
            for f in sorted(fs):
                if f.endswith(".md"):
                    yield os.path.join(base, f)


def front(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
    return meta, txt


def buscar(words):
    ws = [norm(w) for w in words]; n = 0
    for p in files():
        meta, txt = front(p); section = ""
        for i, line in enumerate(txt.splitlines(), 1):
            if line.startswith("#"): section = line.strip("# ").strip()
            if all(w in norm(line) for w in ws):
                rel = os.path.relpath(p, ROOT)
                print(f"{rel}:{i} [{meta.get('tipo', '?')}/{meta.get('confianza', '?')}] ({section}) {line.strip()[:160]}")
                n += 1
    if not n: print("sin resultados")


def lista(tipo=None):
    for p in files():
        meta, _ = front(p)
        if os.path.basename(p) == "README.md" or (tipo and meta.get("tipo") != tipo): continue
        print(f"{os.path.relpath(p, ROOT)} | {meta.get('tipo', '?')} | {meta.get('confianza', '?')} | {meta.get('actualizado', '?')} | {meta.get('titulo', '')}")


def validar():
    errs = []
    for p in files():
        if os.path.basename(p) in ("README.md", "INDEX.md"): continue
        meta, _ = front(p); rel = os.path.relpath(p, ROOT)
        for k in REQ:
            if k not in meta: errs.append(f"{rel}: falta '{k}' en el front matter")
        if meta.get("tipo") and meta["tipo"] not in TIPOS: errs.append(f"{rel}: tipo inválido '{meta['tipo']}'")
        if meta.get("confianza") and meta["confianza"] not in CONF: errs.append(f"{rel}: confianza inválida '{meta['confianza']}'")
        if meta.get("actualizado") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta["actualizado"]):
            errs.append(f"{rel}: fecha inválida '{meta['actualizado']}'")
    idx = os.path.join(ROOT, "knowledge", "INDEX.md")
    if not os.path.exists(idx):
        errs.append("knowledge/INDEX.md no existe")
    else:
        for link in re.findall(r"\]\(([^)#]+)\)", open(idx, encoding="utf-8").read()):
            if not link.startswith("http") and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(idx), link))):
                errs.append(f"INDEX.md enlaza a algo que no existe: {link}")
        listed = set(os.path.normpath(os.path.join(os.path.dirname(idx), l)) for l in re.findall(r"\]\(([^)#]+)\)", open(idx).read()))
        for p in files():
            if os.path.basename(p) != "README.md" and os.path.normpath(p) not in listed and not p.endswith("INDEX.md"):
                errs.append(f"{os.path.relpath(p, ROOT)} no está en knowledge/INDEX.md")
    for e in errs: print("ERROR", e)
    print(f"{len(errs)} errores")
    return 1 if errs else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    if a[0] == "buscar" and len(a) > 1: buscar(a[1:])
    elif a[0] == "lista": lista(a[2] if len(a) > 2 and a[1] == "--tipo" else None)
    elif a[0] == "validar": sys.exit(validar())
    else: print(__doc__); sys.exit(2)
