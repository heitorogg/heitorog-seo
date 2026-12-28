#!/usr/bin/env python3
"""Resume visitas de robôs de busca e IA em logs no formato combined (Apache, Nginx), .gz ou não.

O nome do robô vem do user-agent, que pode ser falsificado. `--verificar` confere
Googlebot e Bingbot por DNS reverso e direto, em até 50 IPs. O relatório não mostra IPs.
"""
import argparse
import gzip
import json
import re
import socket
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

LINHA = re.compile(r'^(\S+) .*?\[([^:\]]+)[^\]]*\] "(?:[A-Z]+) (\S+)[^"]*" (\d{3}) \S+ "[^"]*" "([^"]*)"')
ROBOS = ["Google-Extended", "Googlebot-Image", "Googlebot", "Storebot-Google", "bingbot",
         "OAI-SearchBot", "ChatGPT-User", "GPTBot", "Claude-SearchBot", "Claude-User", "ClaudeBot",
         "PerplexityBot", "Perplexity-User", "Applebot", "meta-externalagent", "meta-webindexer",
         "CCBot", "Bytespider", "Amazonbot", "AhrefsBot", "SemrushBot"]
DOMINIOS = {"Googlebot": (".googlebot.com", ".google.com"),
            "Googlebot-Image": (".googlebot.com", ".google.com"),
            "bingbot": (".search.msn.com",)}
ESTATICO = re.compile(r"\.(css|js|mjs|png|jpe?g|webp|avif|gif|svg|ico|woff2?|ttf|mp4)$", re.I)


def robo(ua):
    baixo = ua.lower()
    return next((r for r in ROBOS if r.lower() in baixo), None)


def linhas(caminho):
    abrir = gzip.open if str(caminho).endswith(".gz") else open
    with abrir(caminho, "rt", encoding="utf-8", errors="replace") as f:
        yield from f


def autentico(ip, sufixos):
    try:
        host = socket.gethostbyaddr(ip)[0]
        return host.endswith(sufixos) and ip in {i[4][0] for i in socket.getaddrinfo(host, None)}
    except OSError:
        return False


def resumir(fontes):
    novo = lambda: {"total": 0, "status": Counter(), "parametros": 0, "estaticos": 0,
                    "pastas": Counter(), "erros": Counter(), "ips": Counter()}
    bots, dias, lidas, ignoradas = defaultdict(novo), set(), 0, 0
    for fonte in fontes:
        for l in fonte:
            m = LINHA.match(l)
            if not m:
                ignoradas += bool(l.strip())
                continue
            lidas += 1
            ip, dia, alvo, status, ua = m.groups()
            dias.add(dia)
            nome = robo(ua)
            if not nome:
                continue
            b, u = bots[nome], urlsplit(alvo)
            b["total"] += 1
            b["status"][status] += 1
            b["ips"][ip] += 1
            b["parametros"] += bool(u.query)
            b["estaticos"] += bool(ESTATICO.search(u.path))
            b["pastas"]["/" + u.path.strip("/").split("/")[0]] += 1
            if status[0] in "45":
                b["erros"][f"{status} {u.path}"] += 1
    return {"lidas": lidas, "ignoradas": ignoradas, "dias": len(dias), "robos": dict(bots)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("logs", nargs="+")
    p.add_argument("--verificar", action="store_true", help="confere Googlebot e Bingbot por DNS")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        r = resumir(linhas(c) for c in a.logs)
    except OSError as e:
        sys.exit(f"Erro: {e}")
    if not r["lidas"]:
        sys.exit("Erro: nenhuma linha reconhecida. O log precisa estar no formato combined.")
    for nome, b in r["robos"].items():
        ips = b.pop("ips")
        if a.verificar and nome in DOMINIOS:
            amostra = [ip for ip, _ in ips.most_common(50)]
            with ThreadPoolExecutor(10) as ex:
                ok = [ip for ip, v in zip(amostra, ex.map(lambda i: autentico(i, DOMINIOS[nome]), amostra)) if v]
            b["visitas_confirmadas"] = sum(ips[i] for i in ok)
            b["visitas_conferidas"] = sum(ips[i] for i in amostra)
        b["pastas"] = dict(b["pastas"].most_common(8))
        b["erros"] = dict(b["erros"].most_common(10))
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print(f"# Robôs no log\n\n{r['lidas']} linhas em {r['dias']} dia(s); "
          f"{r['ignoradas']} fora do formato.\n")
    print("| Robô | Visitas | 2xx | 3xx | 4xx | 5xx | Com parâmetro | Arquivos estáticos |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|")
    ordem = sorted(r["robos"].items(), key=lambda x: -x[1]["total"])
    for nome, b in ordem:
        c = [sum(v for s, v in b["status"].items() if s[0] == k) for k in "2345"]
        print(f"| {nome} | {b['total']} | " + " | ".join(map(str, c)) +
              f" | {b['parametros'] / b['total']:.0%} | {b['estaticos'] / b['total']:.0%} |")
    for nome, b in ordem:
        print(f"\n## {nome}\n\nPastas: " + ", ".join(f"{k} ({v})" for k, v in b["pastas"].items()))
        if b["erros"]:
            print("Erros: " + ", ".join(f"{k} ({v})" for k, v in b["erros"].items()))
        if "visitas_confirmadas" in b:
            print(f"Autênticas por DNS: {b['visitas_confirmadas']} de {b['visitas_conferidas']} conferidas")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
