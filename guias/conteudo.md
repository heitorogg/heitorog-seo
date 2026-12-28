# Palavras-chave e conteúdo

## Pesquisa

Fontes, da mais forte para a mais fraca: Search Console, busca interna do site, atendimento e vendas, autocomplete e perguntas relacionadas, concorrentes, ferramenta paga. `run keyword_discover.py --crawl crawl-summary.json --json` gera sementes.

Volume e dificuldade só com ferramenta que os meça. Sem ela, deixe em branco e ordene por proximidade da compra e força dos concorrentes.

**Português do Brasil**
- Pesquise com e sem acento, singular e plural, e as grafias populares. Escreva a página na forma correta; o buscador trata variações próximas.
- Regionalismo muda a palavra: mandioca, aipim e macaxeira; bergamota, mexerica e tangerina. Confira na SERP se são a mesma intenção antes de criar páginas separadas.
- Modificadores de compra: "preço", "comprar", "onde comprar", "barato", "promoção", "é bom", "vale a pena", "original", "perto de mim", "no Pix", "parcelado", "frete grátis".
- Não traduza lista em inglês. A demanda e o formato da SERP são outros.
- Consulte a SERP com localização Brasil; diga no relatório se não foi possível.

## Agrupar e mapear

Agrupe por **resultado compartilhado**, não por semelhança de texto: muitas URLs iguais no top 10 indicam uma página só. `run serp_overlap.py serp-results.json` calcula; a leitura está em [metodologia](../fontes/claude-seo/seo-cluster/references/serp-overlap-methodology.md).

Mapa: um grupo, uma intenção, uma URL dona. Antes de criar, veja se já existe página que serve. Se duas disputam, escolha a dona, una o que presta e redirecione.

## O que produzir

1. **Portão da novidade.** Leia os três primeiros e complete: "a nossa página será a única que ___". Sem resposta, não escreva. Boas respostas: dado próprio, teste real, foto própria, tabela que ninguém fez, calculadora, experiência de quem usa.
2. **Ordem.** Página perto da venda que já existe, depois a que falta, depois comparações, depois informativo que leva a elas.
3. **Nota.** Impacto no cliente, encaixe com o produto, potencial de busca e recursos. Passe por `priorizar.py`.

## Briefing

Consulta dona e variações; intenção e formato que a SERP pede; leitor e o que ele decide; a frase da novidade; resposta curta para abrir; seções com o que provar em cada uma; fontes e dados próprios; links internos de entrada e saída; título e descrição sugeridos; schema, se couber; próximo passo do leitor; quem assina e por que entende do assunto.

## Escrever e revisar

- Responda nas duas primeiras frases. Depois detalhe.
- Cada afirmação importante com número, exemplo ou fonte aberta por você.
- Tabela para comparar, lista numerada para passos, prosa para o resto.
- Corte introdução genérica, adjetivo sem prova e fecho que repete o texto.
- IA pode ajudar a produzir; publicar em massa sem valor próprio cai na política de abuso de conteúdo em escala.
- Autor real, com experiência ligada ao tema. Em saúde, dinheiro e direito, revisão de profissional.
- Data de atualização só muda quando o conteúdo mudou de verdade.

## Manter

A cada trimestre, para cada página: **manter, atualizar, unir, redirecionar ou remover**. Remova só depois de olhar cliques, links e conversões. Página sem busca pode existir por outros motivos.

## Aprofundar

- [Estratégia de conteúdo](../fontes/marketing/content-strategy/GUIA.md) e [distribuição](../fontes/marketing/content-strategy/references/content-distribution.md)
- [Clusters](../fontes/claude-seo/seo-cluster/GUIA.md) e [briefing por tipo de página](../fontes/claude-seo/seo-content-brief/GUIA.md)
- [Qualidade e E-E-A-T](../fontes/claude-seo/seo-content/GUIA.md) e [sinais de texto de IA](../fontes/marketing/seo-audit/references/ai-writing-detection.md)
- [Páginas de comparação](../fontes/marketing/competitors/GUIA.md)
