#!/usr/bin/env python3
"""Transforma achados em backlog por ondas, respeitando dependências.

Entrada: lista JSON. Cada achado tem
  id, titulo, evidencia, impacto (1-5), confianca (0-1), esforco (1-5)
e, se quiser: acao, medir, bloqueia_indexacao (true/false), depende_de [ids].
Nota = impacto x confiança / esforço. Pré-requisito herda a maior nota do que destrava.
Quem bloqueia indexação vem primeiro.
"""
import argparse
import json
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


def priorizar(achados, capacidade=10):
    itens, erros = {}, []
    for i, x in enumerate(achados):
        quem = x.get("id") or f"item {i + 1}"
        for c in ("id", "titulo", "evidencia"):
            if not str(x.get(c) or "").strip():
                erros.append(f"{quem}: falta {c}")
        for c, lo, hi in (("impacto", 1, 5), ("confianca", 0, 1), ("esforco", 1, 5)):
            v = x.get(c)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not lo <= v <= hi:
                erros.append(f"{quem}: {c} deve ser número de {lo} a {hi}")
        if quem in itens:
            erros.append(f"{quem}: id repetido")
        itens[quem] = dict(x)
    for k, x in itens.items():
        erros += [f"{k}: depende de id inexistente {d}" for d in x.get("depende_de", []) if d not in itens]
    if erros:
        raise ValueError("; ".join(erros))
    try:
        ordem = list(TopologicalSorter({k: x.get("depende_de", []) for k, x in itens.items()}).static_order())
    except CycleError as e:
        raise ValueError("dependência circular: " + " → ".join(e.args[1])) from e
    for x in itens.values():
        x["nota"] = round(x["impacto"] * x["confianca"] / x["esforco"], 2)
        x["urgencia"] = (bool(x.get("bloqueia_indexacao")), x["nota"])
    for k in reversed(ordem):
        for d in itens[k].get("depende_de", []):
            itens[d]["urgencia"] = max(itens[d]["urgencia"], itens[k]["urgencia"])
    feitos, saida, onda, uso = set(), [], 1, 0
    while len(feitos) < len(itens):
        prontos = [k for k in itens if k not in feitos and set(itens[k].get("depende_de", [])) <= feitos]
        k = max(prontos, key=lambda k: (itens[k]["urgencia"], -itens[k]["esforco"]))
        if uso and uso + itens[k]["esforco"] > capacidade:
            onda, uso = onda + 1, 0
        uso += itens[k]["esforco"]
        feitos.add(k)
        saida.append({**itens[k], "onda": onda})
    return saida


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("achados")
    p.add_argument("--capacidade", type=float, default=10, help="pontos de esforço por onda (padrão 10)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        r = priorizar(json.loads(Path(a.achados).read_text(encoding="utf-8-sig")), a.capacidade)
    except (OSError, ValueError) as e:
        sys.exit(f"Erro: {e}")
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    onda = 0
    for x in r:
        if x["onda"] != onda:
            onda = x["onda"]
            print(f"\n## Onda {onda}\n")
        trava = " · **bloqueia indexação**" if x.get("bloqueia_indexacao") else ""
        print(f"### {x['id']}: {x['titulo']}\n\nNota {x['nota']} (impacto {x['impacto']}, "
              f"confiança {x['confianca']}, esforço {x['esforco']}){trava}\n\n- Evidência: {x['evidencia']}")
        for c, rotulo in (("acao", "Ação"), ("medir", "Como saber se funcionou")):
            if x.get(c):
                print(f"- {rotulo}: {x[c]}")
        if x.get("depende_de"):
            print(f"- Depende de: {', '.join(x['depende_de'])}")
        print()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
