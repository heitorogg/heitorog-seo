# Autoridade: links e menções

## O gargalo é link?

Compare a **página** com as que ganham dela, não domínio com domínio.

| O que se vê | Leitura | Ação |
|---|---|---|
| Concorrentes têm muito mais domínios relevantes para a página | Falta autoridade | Este guia |
| Links parecidos, eles ganham | Conteúdo ou intenção | [auditoria](auditoria.md#uma-página) |
| Eles rankeiam com poucos links | Disputa leve | Conteúdo e links internos |

## Links internos primeiro

São grátis e estão sob controle. `links_internos.py crawl-summary.json --gsc paginas.csv` sugere origens. Confira se o link já existe, coloque no meio do texto e use âncora que descreva o destino. Não espalhe a mesma âncora exata em todo o site.

## Links externos, por ordem de retorno

1. Menções à marca sem link.
2. Fornecedores, fabricantes, clientes, parceiros, associações, universidades com relação real.
3. Links que apontam para 404: redirecione.
4. Listas "melhores X" que Google e IA já mostram: peça avaliação honesta.
5. Ativo citável: estatística do setor mantida em dia, calculadora, estudo com dado próprio, glossário.
6. Imprensa e podcasts, com dado ou porta-voz de verdade.

No Brasil, veículos regionais e de nicho costumam ser mais acessíveis que os grandes portais. Dado local (por estado, por cidade) é uma boa pauta.

Qualifique: o público do site compraria? Tem leitor real? Há responsável identificado? O link leva a uma página que precisa?

Escreva os e-mails para o usuário aprovar. Não envie sem o sim para a lista **e** o texto.

## Regra do link pago

Pagamento, produto grátis ou troca em massa por link que passa crédito viola a política do Google. Com `rel="sponsored"` ou `nofollow` e aviso de publicidade, está dentro. Diga isso uma vez, com o risco, e deixe a decisão com o usuário. Rede de blogs e criação automática de links: não faça.

Link ruim que apareceu sozinho costuma ser ignorado pelo Google. Disavow é para ação manual ou histórico claro de compra, com revisão humana.

## Medir

Domínios novos por página-alvo, posição da consulta-alvo, menções em páginas citadas por IA, visitas e vendas vindas do link.

## Aprofundar

[Táticas](../fontes/marketing/link-building/references/tactics.md), [prospecção](../fontes/marketing/link-building/references/prospecting-and-outreach.md), [risco](../fontes/marketing/link-building/references/risk-policy.md), [análise de perfil](../fontes/claude-seo/seo-backlinks/GUIA.md), [fontes grátis](../fontes/claude-seo/seo/references/free-backlink-sources.md).
