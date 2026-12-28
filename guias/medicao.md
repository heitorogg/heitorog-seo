# Medição e oportunidades

## Dados do Search Console

- **Com API**: `run google_auth.py --check`; depois `run gsc_query.py --domain exemplo.com.br --days 28 --json > atual.json`. Traz consulta e página juntas, o que permite ver canibalização. Configuração em [autenticação](../fontes/claude-seo/seo-google/references/auth-setup.md); credenciais são criadas pelo usuário.
- **Sem API**: Desempenho > Exportar > CSV. Use `Consultas.csv` ou `Páginas.csv` do pacote. Exporte cada período separado, sem o modo comparar.

```
python "<SKILL_DIR>/scripts/gsc_insights.py" atual.json --anterior antes.json --marca "marca" --minimo 100
```

O script mostra números; a decisão é sua:

| Lista | Próximo passo |
|---|---|
| Perto do topo (8 a 20) | Só as que dão dinheiro. Compare com os três primeiros; ver [página](auditoria.md#uma-página) |
| CTR abaixo do padrão | Olhe a SERP antes: anúncio, Shopping ou IA podem explicar. Se não, teste título e descrição |
| Canibalização | Mesma intenção? Una. Intenções diferentes? Diferencie |
| Quedas | [queda](queda.md) |

Consultas raras são omitidas pelo Google, então a soma das linhas fica abaixo do total. A posição é média, não a que o usuário vê.

## Indicadores

- **Resultado**: receita ou leads orgânicos, cliques sem marca.
- **Antecedentes**: páginas importantes indexadas, posição do grupo-alvo, links internos para as páginas de dinheiro.
- **Saúde**: 5xx, LCP, INP e CLS de campo, itens reprovados no Merchant.
- **IA**: frequência de citação e de recomendação na carteira de perguntas.

Tráfego de marca separado, sempre. Ele sobe com mídia e disfarça SEO parado.

## Experimentos

1. Hipótese: "mudar X em Y páginas aumenta Z, porque W".
2. Grupo de teste e controle com template e tendência parecidos. Com poucas páginas, trate como antes e depois e admita a incerteza.
3. Uma mudança. Data anotada. Sem update ou promoção no meio, se der para escolher.
4. 3 a 4 semanas no mínimo após o Google recrawlear.
5. Compare a **diferença** entre grupos, não só o teste contra o passado.
6. Decida: ampliar, desfazer ou repetir. Guarde também o que não funcionou.

## Projeção

Use faixa: `impressões x (CTR esperado - CTR atual) x conversão x ticket`, com CTR tirado do próprio site e três cenários. Mostre as premissas. Sem dado de conversão, pare nos cliques.

## Aprofundar

[APIs do Google](../fontes/claude-seo/seo-google/GUIA.md), [Search Console](../fontes/claude-seo/seo-google/references/search-console-api.md), [Bing e IndexNow](../fontes/claude-seo/seo-bing/GUIA.md), [dados pagos](../fontes/claude-seo/seo-dataforseo/GUIA.md).
