"""Rode com: python -m unittest test_scripts (dentro da pasta scripts)."""
import json
import tempfile
import unittest
from pathlib import Path

from gsc_insights import analisar, decimal, inteiro, ler, markdown
from links_internos import sugerir
from logs_bots import resumir
from mapa_redirects import mapear
from priorizar import priorizar


def l(consulta, pagina, cliques, impressoes, posicao):
    return dict(consulta=consulta, pagina=pagina, cliques=cliques, impressoes=impressoes, posicao=posicao)


class Gsc(unittest.TestCase):
    def arquivo(self, texto):
        f = Path(self.enterContext(tempfile.TemporaryDirectory())) / "x"
        f.write_text(texto, encoding="utf-8-sig")
        return f

    def test_numeros(self):
        self.assertEqual([inteiro(v) for v in ("1.234", "1,234", "1234", 12.0, "12.0", "")],
                         [1234, 1234, 1234, 12, 12, 0])
        self.assertEqual([decimal(v) for v in ("12,3", "12.3", 4)], [12.3, 12.3, 4.0])

    def test_csv_portugues_e_ingles(self):
        pt = self.arquivo('Principais consultas,Cliques,Impressões,CTR,Posição\ntênis,10,"1.200","0,8%","9,5"\n')
        en = self.arquivo("Top queries,Clicks,Impressions,CTR,Position\ntênis,10,1200,0.8%,9.5\n")
        self.assertEqual(ler(pt), ler(en))
        self.assertEqual(ler(pt)[0], l("tênis", "", 10, 1200, 9.5))

    def test_csv_paginas_com_ponto_e_virgula(self):
        f = self.arquivo("Páginas principais;Cliques;Impressões;CTR;Posição\nhttps://a.com/;1;2;50%;3,0\n")
        self.assertEqual(ler(f), [l("", "https://a.com/", 1, 2, 3.0)])

    def test_json_do_motor(self):
        f = self.arquivo(json.dumps({"error": None, "dimensions": ["page", "query"], "rows": [
            {"keys": ["/p", "q"], "clicks": 1, "impressions": 9, "ctr": 11.1, "position": 2.5}]}))
        self.assertEqual(ler(f), [l("q", "/p", 1, 9, 2.5)])

    def test_recusa_modo_comparar(self):
        f = self.arquivo("Query,Last 28 days Clicks,Previous 28 days Clicks,Impressions,Position\n")
        with self.assertRaises(ValueError):
            ler(f)

    def test_analise(self):
        base = [l(f"q{i}", f"/{i}", 100, 1000, 3) for i in range(6)]
        r = analisar(base + [l("ruim", "/r", 10, 1000, 3), l("quase", "/q", 1, 500, 11),
                             l("Minha Márca", "/", 1, 900, 12),
                             l("dup", "/a", 5, 300, 9), l("dup", "/b", 4, 200, 10)], marca=["minha marca"])
        self.assertEqual([x["consulta"] for x in r["ctr_baixo"]], ["ruim"])
        self.assertEqual(r["ctr_baixo"][0]["cliques_possiveis"], 90)
        self.assertNotIn("Minha Márca", [x["consulta"] for x in r["perto_do_topo"]])
        self.assertEqual([c["consulta"] for c in r["canibalizacao"]], ["dup"])

    def test_causas_da_queda(self):
        antes = [l(c, "", 100, 1000, 3) for c in ("pos", "dem", "clk", "sumiu", "igual")]
        agora = [l("pos", "", 20, 900, 8), l("dem", "", 40, 400, 3), l("clk", "", 40, 1000, 3), l("igual", "", 98, 1000, 3)]
        r = analisar(agora, antes)
        self.assertEqual({q["consulta"]: q["causa"].split()[0] for q in r["quedas"]},
                         {"pos": "posição", "dem": "demanda", "clk": "clique", "sumiu": "sumiu"})
        self.assertIn("27/04/2026", markdown(r))


class Outros(unittest.TestCase):
    def test_links(self):
        def pg(u, t, n, **k):
            return dict(url=u, final_url=u, status=200, title=t, h1=[], inlinks=n, depth=1, canonical=None, **k)
        c = {"pages": [pg("https://a.com/tenis-corrida", "Tênis de corrida", 9),
                       pg("https://a.com/tenis-corrida-trilha", "Tênis corrida trilha", 1),
                       pg("https://a.com/camisas", "Camisas", 8), pg("https://a.com/contato", "Contato", 9)]}
        r = sugerir(c, [l("", "https://www.a.com/tenis-corrida-trilha/", 1, 500, 11)])
        self.assertEqual((r[0]["alvo"], r[0]["origens"][0]["url"], r[0]["impressoes"]),
                         ("https://a.com/tenis-corrida-trilha", "https://a.com/tenis-corrida", 500))

    def test_links_ignora_nome_do_site(self):
        nomes = ["mesa", "cadeira", "sofa", "cama", "estante"]
        c = {"pages": [dict(url=f"https://a.com/{n}", status=200, title=f"{n} | Loja Exemplo", h1=[],
                            inlinks=i, depth=1) for i, n in enumerate(nomes)]}
        self.assertEqual(sugerir(c), [])

    def test_logs(self):
        mod = '66.249.66.1 - - [10/Dec/2026:10:00:00 -0300] "GET {} HTTP/1.1" {} 12 "-" "{}"'
        r = resumir([[mod.format("/p/x?cor=1", 200, "Googlebot/2.1"), mod.format("/p/y", 404, "Googlebot/2.1"),
                      mod.format("/", 200, "GPTBot/1.2"), mod.format("/", 200, "Mozilla"), "lixo"]])
        g = r["robos"]["Googlebot"]
        self.assertEqual((r["lidas"], r["ignoradas"], g["total"], g["parametros"], dict(g["erros"])),
                         (4, 1, 2, 1, {"404 /p/y": 1}))
        self.assertEqual(set(r["robos"]), {"Googlebot", "GPTBot"})

    def test_redirects(self):
        r = mapear(["http://v.com/sobre.html", "http://v.com/loja/tenis-azul", "http://v.com/tenis-corrida-masculino-preto",
                    "http://v.com/zzz"],
                   ["https://n.com/", "https://n.com/sobre", "https://n.com/p/tenis-azul", "https://n.com/p/tenis-corrida-masculino"])
        self.assertEqual([(x[1].removeprefix("https://n.com"), x[3]) for x in r],
                         [("/sobre", "ok"), ("/p/tenis-azul", "ok"), ("/p/tenis-corrida-masculino", "revisar"), ("", "sem_destino")])

    def test_redirect_nao_troca_numero_do_produto(self):
        r = mapear(["http://v.com/c/item-7-azul"], ["https://n.com/p/item-809-azul", "https://n.com/p/peca-7-azul"])
        self.assertEqual((r[0][1], r[0][3]), ("https://n.com/p/peca-7-azul", "revisar"))
        self.assertEqual(mapear(["http://v.com/c/item-7-azul"], ["https://n.com/p/item-809-azul"])[0][3], "sem_destino")

    def test_prioridade(self):
        def a(i, imp, esf, **k):
            return dict(id=i, titulo=i, evidencia="vi", impacto=imp, confianca=1, esforco=esf, **k)
        r = priorizar([a("facil", 3, 1), a("base", 1, 5), a("ouro", 5, 1, depende_de=["base"]),
                       a("noindex", 2, 2, bloqueia_indexacao=True)], capacidade=7)
        self.assertEqual([x["id"] for x in r], ["noindex", "base", "ouro", "facil"])
        self.assertEqual([x["onda"] for x in r], [1, 1, 2, 2])
        with self.assertRaisesRegex(ValueError, "evidencia"):
            priorizar([{**a("x", 1, 1), "evidencia": ""}])
        with self.assertRaisesRegex(ValueError, "circular"):
            priorizar([a("x", 1, 1, depende_de=["y"]), a("y", 1, 1, depende_de=["x"])])


if __name__ == "__main__":
    unittest.main()
