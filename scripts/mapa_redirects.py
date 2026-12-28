#!/usr/bin/env python3
"""Propõe o mapa de redirecionamentos 301 de uma migração.

Entradas: um arquivo de URLs antigas e um de novas, uma por linha.
Caminho igual ou mesmo final de URL sai como "ok"; semelhança sai como "revisar";
sem par sai como "sem_destino". Nunca manda para a home por falta de opção.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import unquote, urlsplit

from gsc_insights import sem_acento


def caminho(u):
    s = urlsplit(u.strip())
    p = sem_acento(unquote(s.path)).rstrip("/") or "/"
    p = re.sub(r"/index\.(html?|php)$|\.(html?|php|aspx?)$", "", p) or "/"
    return p + (f"?{s.query}" if s.query else "")


def slug(p):
    return p.split("?")[0].rsplit("/", 1)[-1]


def partes(p):
    return set(re.findall(r"[a-z]{2,}|\d+", p))


def mapear(antigas, novas, corte=0.6):
    novas = list(dict.fromkeys(novas))
    por_caminho, por_slug, indice = {}, defaultdict(list), defaultdict(set)
    cam = {n: caminho(n) for n in novas}
    for n, c in cam.items():
        por_caminho.setdefault(c, n)
        por_slug[slug(c)].append(n)
        for t in partes(c):
            indice[t].add(n)
    saida = []
    for a in dict.fromkeys(antigas):
        c = caminho(a)
        if c in por_caminho:
            saida.append((a, por_caminho[c], 1.0, "ok", "mesmo caminho"))
            continue
        s = slug(c)
        if s and "?" not in c and len(por_slug[s]) == 1:
            saida.append((a, por_slug[s][0], 0.95, "ok", "mesmo final de URL"))
            continue
        votos = Counter()
        for t in partes(c):
            for n in indice.get(t, ()):
                votos[n] += 1 / len(indice[t])  # termo raro identifica melhor
        melhor, nota = "", 0.0
        for n, _ in votos.most_common(50):
            pa, pn = partes(c), partes(cam[n])
            v = 0.5 * len(pa & pn) / len(pa | pn) + 0.5 * SequenceMatcher(None, s, slug(cam[n])).ratio()
            na, nn = set(re.findall(r"\d+", s)), set(re.findall(r"\d+", slug(cam[n])))
            if na and nn and not na & nn:
                v *= 0.6  # números diferentes costumam ser produtos diferentes
            if v > nota:
                melhor, nota = n, v
        if nota >= corte:
            saida.append((a, melhor, round(nota, 2), "revisar", "semelhança"))
        else:
            saida.append((a, "", round(nota, 2), "sem_destino", "decidir: categoria equivalente ou 410"))
    return saida


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("antigas")
    p.add_argument("novas")
    p.add_argument("-o", "--saida", default="redirects.csv")
    a = p.parse_args()
    try:
        listas = [[l.strip() for l in Path(f).read_text(encoding="utf-8-sig").splitlines() if l.strip()]
                  for f in (a.antigas, a.novas)]
        r = mapear(*listas)
        with open(a.saida, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["de", "para", "confianca", "situacao", "motivo"])
            w.writerows(r)
    except (OSError, ValueError) as e:
        sys.exit(f"Erro: {e}")
    print(f"{len(r)} URLs em {a.saida}: " +
          ", ".join(f"{v} {k}" for k, v in Counter(x[3] for x in r).most_common()))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
