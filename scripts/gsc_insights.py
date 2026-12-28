#!/usr/bin/env python3
"""Oportunidades, canibalização e quedas a partir de dados do Search Console.

Aceita CSV exportado (português ou inglês) e o JSON de `gsc_query.py --json`.
Canibalização só aparece quando cada linha tem consulta E página (API ou planilha);
o CSV baixado da interface traz uma dimensão por arquivo.
"""
import argparse
import csv
import json
import re
import statistics
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

CAMPOS = {
    "consulta": r"consulta|quer(y|ies)",
    "pagina": r"pagina|page|^url$",
    "cliques": r"clique|click",
    "impressoes": r"impress",
    "posicao": r"posi",
}


def sem_acento(t):
    t = unicodedata.normalize("NFD", str(t))
    return "".join(c for c in t if unicodedata.category(c) != "Mn").lower().strip()


def inteiro(v):
    """Aceita 1234, "1.234", "1,234" e 1234.0."""
    if isinstance(v, (int, float)):
        return int(v)
    return int(re.sub(r"\D", "", re.sub(r"[.,]0$", "", str(v).strip())) or 0)


def decimal(v):
    if isinstance(v, (int, float)):
        return float(v)
    t = str(v).strip()
    return float(t.replace(".", "").replace(",", ".") if "," in t else t or 0)


def linha(consulta, pagina, cliques, impressoes, posicao):
    return {"consulta": consulta, "pagina": pagina, "cliques": inteiro(cliques),
            "impressoes": inteiro(impressoes), "posicao": decimal(posicao)}


def ler(caminho):
    texto = Path(caminho).read_text(encoding="utf-8-sig")
    if texto.lstrip().startswith("{"):
        dados = json.loads(texto)
        if dados.get("error"):
            raise ValueError(f"{caminho}: a coleta falhou: {dados['error']}")
        dims = dados.get("dimensions") or ["query", "page"]
        saida = []
        for r in dados.get("rows", []):
            chave = dict(zip(dims, r["keys"]))
            saida.append(linha(chave.get("query", ""), chave.get("page", ""),
                               r["clicks"], r["impressions"], r["position"]))
        return saida
    primeira = texto.splitlines()[0] if texto.strip() else ""
    delim = max(",;\t", key=primeira.count)
    leitor = csv.reader(texto.splitlines(), delimiter=delim)
    cab = [sem_acento(c) for c in next(leitor, [])]
    col = {}
    for campo, padrao in CAMPOS.items():
        achados = [i for i, c in enumerate(cab) if re.search(padrao, c)]
        if len(achados) > 1:
            raise ValueError(f"{caminho}: mais de uma coluna de {campo}. "
                             "Exporte cada período em um arquivo, sem o modo comparar.")
        if achados:
            col[campo] = achados[0]
    faltam = {"cliques", "impressoes", "posicao"} - col.keys()
    if faltam or not {"consulta", "pagina"} & col.keys():
        raise ValueError(f"{caminho}: colunas não reconhecidas. Cabeçalho lido: {cab}")
    return [linha(r[col["consulta"]] if "consulta" in col else "",
                  r[col["pagina"]] if "pagina" in col else "",
                  r[col["cliques"]], r[col["impressoes"]], r[col["posicao"]])
            for r in leitor if any(r)]


def ctr(r):
    return r["cliques"] / r["impressoes"] if r["impressoes"] else 0.0


def curva_ctr(linhas, minimo):
    """CTR mediano por posição no próprio site. Faixa com menos de 5 linhas fica de fora."""
    faixas = defaultdict(list)
    for r in linhas:
        if r["impressoes"] >= minimo and r["posicao"] < 20.5:
            faixas[max(1, round(r["posicao"]))].append(ctr(r))
    return {p: statistics.median(v) for p, v in sorted(faixas.items()) if len(v) >= 5}


def chave(r):
    return r["consulta"], r["pagina"]


def analisar(atual, anterior=None, marca=(), minimo=100, limite=20):
    termos = [sem_acento(m) for m in marca if m.strip()]
    base = [r for r in atual if not any(m in sem_acento(r["consulta"]) for m in termos)]
    curva = curva_ctr(base, minimo)
    grandes = [r for r in base if r["impressoes"] >= minimo]

    perto = sorted((r for r in grandes if 8 <= r["posicao"] <= 20),
                   key=lambda r: -r["impressoes"])[:limite]
    ctr_baixo = []
    for r in grandes:
        ref = curva.get(max(1, round(r["posicao"])))
        if r["posicao"] <= 7.5 and ref and ctr(r) < ref * 0.6:
            ctr_baixo.append({**r, "ctr": ctr(r), "ctr_tipico": ref,
                              "cliques_possiveis": round(r["impressoes"] * (ref - ctr(r)))})
    ctr_baixo.sort(key=lambda r: -r["cliques_possiveis"])

    grupos = defaultdict(list)
    for r in base:
        if r["consulta"] and r["pagina"]:
            grupos[r["consulta"]].append(r)
    canibal = []
    for consulta, rs in grupos.items():
        total = sum(r["impressoes"] for r in rs)
        fortes = [r for r in rs if total and r["impressoes"] / total >= 0.2]
        if total >= minimo and len(fortes) > 1:
            canibal.append({"consulta": consulta, "impressoes": total,
                            "paginas": sorted(fortes, key=lambda r: -r["cliques"])})
    canibal.sort(key=lambda c: -c["impressoes"])

    quedas = []
    if anterior is not None:
        agora = {chave(r): r for r in atual}
        for a in anterior:
            n = agora.get(chave(a), {**a, "cliques": 0, "impressoes": 0, "posicao": None})
            perda = a["cliques"] - n["cliques"]
            if perda < 5 or perda < a["cliques"] * 0.2:
                continue
            if n["posicao"] is None:
                causa = "sumiu dos dados: checar indexação, redirecionamento e filtro do export"
            elif n["posicao"] - a["posicao"] >= 1.5:
                causa = "posição"
            elif n["impressoes"] < a["impressoes"] * 0.8:
                causa = "demanda ou cobertura (menos impressões na mesma posição)"
            elif ctr(n) < ctr(a) * 0.8:
                causa = "clique (mesma posição, CTR menor: snippet, SERP ou IA)"
            else:
                causa = "mista"
            quedas.append({"consulta": a["consulta"], "pagina": a["pagina"], "perda": perda,
                           "antes": a, "agora": n, "causa": causa})
        quedas.sort(key=lambda q: -q["perda"])
    return {"linhas": len(atual), "sem_marca": len(base), "curva_ctr": curva,
            "perto_do_topo": perto, "ctr_baixo": ctr_baixo[:limite],
            "canibalizacao": canibal[:limite], "quedas": quedas[:limite],
            "tem_pares": bool(grupos), "comparou": anterior is not None}


def cel(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def nome(r):
    return cel(" → ".join(x for x in (r["consulta"], r["pagina"]) if x))


def markdown(a):
    o = ["# Search Console: oportunidades", "",
         f"{a['linhas']} linhas, {a['sem_marca']} depois de tirar a marca.", "",
         "## Perto do topo (posição 8 a 20)", "",
         "| Consulta / página | Impressões | Cliques | Posição |", "|---|--:|--:|--:|"]
    o += [f"| {nome(r)} | {r['impressoes']} | {r['cliques']} | {r['posicao']:.1f} |"
          for r in a["perto_do_topo"]] or ["| nenhuma | | | |"]
    o += ["", "## CTR abaixo do padrão deste site", ""]
    if a["curva_ctr"]:
        o += ["Cliques possíveis = ganho se o CTR chegasse à mediana do site na mesma posição. "
              "É teto de referência, não previsão.", "",
              "| Consulta / página | Posição | CTR | CTR típico | Cliques possíveis |",
              "|---|--:|--:|--:|--:|"]
        o += [f"| {nome(r)} | {r['posicao']:.1f} | {r['ctr']:.1%} | {r['ctr_tipico']:.1%} | "
              f"{r['cliques_possiveis']} |" for r in a["ctr_baixo"]] or ["| nenhuma | | | | |"]
    else:
        o += ["Não medido: poucos dados para montar a curva de CTR do site."]
    o += ["", "## Canibalização provável", ""]
    if not a["tem_pares"]:
        o += ["Não medido: o arquivo não traz consulta e página na mesma linha."]
    elif a["canibalizacao"]:
        for c in a["canibalizacao"]:
            o += [f"- **{cel(c['consulta'])}** ({c['impressoes']} impressões)"]
            o += [f"  - {cel(p['pagina'])}: posição {p['posicao']:.1f}, {p['cliques']} cliques"
                  for p in c["paginas"]]
        o += ["", "Só é problema se as páginas servem à mesma intenção. Confira antes de unir."]
    else:
        o += ["Nenhuma encontrada."]
    if a["comparou"]:
        o += ["", "## Quedas de cliques", "",
              "| Consulta / página | Cliques | Posição | Causa provável |", "|---|--:|--:|---|"]
        for q in a["quedas"]:
            n = q["agora"]["posicao"]
            o += [f"| {nome(q)} | {q['antes']['cliques']} → {q['agora']['cliques']} | "
                  f"{q['antes']['posicao']:.1f} → {'-' if n is None else f'{n:.1f}'} | {q['causa']} |"]
        o += ["", "Impressões, CTR e posição não são comparáveis entre períodos dos dois lados de "
              "27/04/2026 (erro de registro do Google). Nesse caso, use só cliques."]
    return "\n".join(o)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("atual")
    p.add_argument("--anterior", help="mesmo formato, período anterior de igual duração")
    p.add_argument("--marca", action="append", default=[], help="termo de marca a excluir (repita)")
    p.add_argument("--minimo", type=int, default=100, help="impressões mínimas (padrão 100)")
    p.add_argument("--limite", type=int, default=20)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        r = analisar(ler(a.atual), ler(a.anterior) if a.anterior else None,
                     a.marca, a.minimo, a.limite)
    except (OSError, ValueError, KeyError, IndexError) as e:
        sys.exit(f"Erro: {e}")
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else markdown(r))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
