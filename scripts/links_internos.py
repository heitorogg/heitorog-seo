#!/usr/bin/env python3
"""Sugere links internos a partir do JSON de `crawl_site.py`, com ou sem dados do GSC.

Alvo: página indexável com poucos links recebidos e, se houver GSC, com demanda.
Origem: página de assunto parecido (título, H1 e URL) que recebe mais links.
O crawl não lista cada link, então confira se a origem já aponta para o alvo.
"""
import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from gsc_insights import ler, sem_acento

VAZIAS = set("""a o as os e de da do das dos em no na nos nas para por com sem um uma que se
the of and to in for with on www com br html php index blog produto produtos categoria""".split())


def termos(p):
    texto = " ".join([p.get("title") or "", " ".join(p.get("h1") or []),
                      re.sub(r"[-_/]", " ", unquote(urlsplit(p["url"]).path))])
    return {t for t in re.findall(r"[a-z0-9]{3,}", sem_acento(texto)) if t not in VAZIAS}


def norm(u):
    s = urlsplit(u)
    return s.netloc.lower().removeprefix("www.") + (s.path.rstrip("/") or "/") + \
        (f"?{s.query}" if s.query else "")


def sugerir(crawl, gsc=(), max_alvos=20, origens=3):
    pags = {}
    for p in crawl["pages"]:
        final = p.get("final_url") or p["url"]
        canon = p.get("canonical")
        if p.get("status") == 200 and (not canon or norm(canon) == norm(final)):
            pags.setdefault(norm(final), {**p, "url": final})
    demanda = Counter()
    for r in gsc:
        if r["pagina"]:
            demanda[norm(r["pagina"])] += r["impressoes"]
    lista = list(pags.values())
    if len(lista) < 3:
        return []
    ts = {p["url"]: termos(p) for p in lista}
    df = Counter(t for s in ts.values() for t in s)
    # Termo presente em muitas páginas (nome do site, menu) não indica assunto.
    peso = {t: math.log(len(lista) / n) for t, n in df.items() if n <= max(2, len(lista) * 0.3)}
    mediana = sorted(p["inlinks"] for p in lista)[len(lista) // 2]
    alvos = [p for p in lista if p["inlinks"] <= mediana and p.get("depth") != 0
             and p["inlinks"] < len(lista) * 0.8  # já está no menu ou rodapé
             and (not demanda or demanda[norm(p["url"])])]
    alvos.sort(key=lambda p: (-demanda[norm(p["url"])], p["inlinks"], p["url"]))
    saida = []
    for a in alvos:
        cand = []
        for o in lista:
            comuns = ts[a["url"]] & ts[o["url"]] & peso.keys()
            nota = sum(peso[t] for t in comuns)
            if o is not a and nota > 0 and o["inlinks"] >= a["inlinks"]:
                cand.append((nota, o["inlinks"], o["url"], sorted(comuns, key=lambda t: -peso[t])[:4]))
        cand.sort(key=lambda c: (-c[0], -c[1], c[2]))
        if cand:
            saida.append({"alvo": a["url"], "links_recebidos": a["inlinks"],
                          "impressoes": demanda[norm(a["url"])] if demanda else None,
                          "origens": [{"url": c[2], "em_comum": c[3]} for c in cand[:origens]]})
        if len(saida) == max_alvos:
            break
    return saida


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("crawl")
    p.add_argument("--gsc", help="export de páginas (CSV) ou JSON do gsc_query")
    p.add_argument("--limite", type=int, default=20)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        crawl = json.loads(Path(a.crawl).read_text(encoding="utf-8-sig"))
        r = sugerir(crawl, ler(a.gsc) if a.gsc else (), a.limite)
    except (OSError, ValueError, KeyError, IndexError) as e:
        sys.exit(f"Erro: {e}")
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print("# Links internos sugeridos\n")
    if (crawl.get("meta") or {}).get("truncated"):
        print("Crawl parcial: a contagem de links recebidos pode estar abaixo do real.\n")
    for s in r:
        imp = "" if s["impressoes"] is None else f", {s['impressoes']} impressões"
        print(f"- **{s['alvo']}** ({s['links_recebidos']} páginas apontam{imp})")
        for o in s["origens"]:
            print(f"  - de {o['url']} (em comum: {', '.join(o['em_comum'])})")
    if not r:
        print("Nenhuma sugestão: poucas páginas ou nenhum assunto em comum.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
