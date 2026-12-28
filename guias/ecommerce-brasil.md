# E-commerce no Brasil

Em loja, o maior retorno costuma estar em **categoria**, depois produto, depois guia de compra. Confirme com os dados da loja.

## Arquitetura e filtros

- Cada busca comercial com demanda e sortimento precisa de uma categoria com URL fixa, título próprio e links no menu ou na categoria mãe.
- Filtro vira página indexável só se tiver demanda, produtos suficientes e texto próprio: "tênis de corrida feminino" sim; "tênis azul 37 menor preço" não.
- Demais combinações: evite criar links rastreáveis; escolha **uma** saída por padrão. Com `noindex`, o robô precisa conseguir ler a página. Com bloqueio em robots.txt, ele não lê o `noindex`.
- Ordenação, busca interna, carrinho e sessão ficam fora do índice.
- Paginação com `<a href>` e canonical para si mesma, não para a página 1. Rolagem infinita precisa dessas URLs por trás.

## Categoria

Produtos primeiro. Texto curto e útil no topo, detalhes embaixo: como escolher, medidas, diferença entre tipos, dúvidas do atendimento. Links para subcategorias e guias. Sem bloco de palavras-chave no rodapé.

## Produto

- Título: tipo + marca + modelo + atributo que decide.
- Descrição própria nos produtos que mais vendem. Texto do fabricante, igual em todo lugar, não diferencia.
- Medidas, material, compatibilidade, o que vem na caixa, garantia, prazo e troca como texto, não só imagem.
- Variações: uma URL por variação só se há busca por ela; caso contrário, uma página com seletor. Marque com `ProductGroup`.
- **Sem estoque temporário**: mantenha a página, marque a disponibilidade e ofereça similares. **Fora de linha**: redirecione ao sucessor direto; se não há, mantenha enquanto for útil ou devolva 404/410.
- Avaliações reais, inclusive as ruins, com texto no HTML.

## Preço, Pix e parcelamento

- O preço no schema deve ser o que aparece na página e que qualquer comprador consegue pagar no checkout. Preço diferente entre página, schema e feed derruba itens no Merchant Center.
- Preço no Pix: mostre ao lado do preço normal, com a condição clara. Antes de usá-lo como preço principal no schema ou no feed, confira a regra vigente do Merchant Center para preço condicionado a forma de pagamento.
- Parcelamento: o Merchant Center tem o atributo [`installment`](https://support.google.com/merchants/answer/6324474), disponível no Brasil, com `months`, `amount` e `downpayment`. Não achamos documentação para parcela no JSON-LD da página: não declare valor de parcela em `price`.
- Moeda `BRL`, número com ponto e sem símbolo: `"199.90"`.

## Confiança e lei

Isto é checklist, não parecer jurídico; confirme com advogado.

- O [Decreto 7.962/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) exige, em destaque, CNPJ ou CPF, endereço físico e eletrônico e as características essenciais do produto.
- O CDC (art. 49) dá 7 dias de arrependimento em compra fora da loja física. A política de troca, a página e o `hasMerchantReturnPolicy` precisam dizer a mesma coisa.
- Banner de consentimento (LGPD) não pode cobrir o conteúdo para o robô nem causar salto de layout.
- Reputação pesa na decisão: veja o que aparece ao buscar "[marca] é confiável" e "[marca] Reclame Aqui". Responda e resolva; não compre avaliação.

## Merchant Center e marketplaces

- Feed gratuito ativo, GTIN correto, título e preço iguais aos da página, frete e devolução configurados.
- Se a loja também vende em marketplace, o anúncio pode ganhar da própria página. Diferencie a loja com conteúdo, kit, garantia ou atendimento, e não copie a descrição.

## Plataforma

Identifique antes de recomendar (VTEX, Shopify, Nuvemshop, Tray, Loja Integrada, WooCommerce, Magento, própria). Descubra na documentação dela o que é editável: robots, canonical, URLs, filtros, schema do tema. Recomendação que a plataforma não permite não serve. Cheque schema duplicado entre tema e aplicativo. Se a sessão tem MCP ou API da loja, leia o estado real por ela e só altere com o sim do usuário.

## Datas

Página fixa por evento (`/black-friday`, sem o ano na URL), no ar o ano todo e atualizada meses antes. Atenda em seguida Dia das Mães, Namorados (12 de junho), Pais (agosto), Crianças (12 de outubro) e Natal, conforme o sortimento.

## Medir

Cliques sem marca por template, receita orgânica por categoria, proporção de produtos indexados com estoque, itens reprovados no Merchant.

## Aprofundar

- [E-commerce](../fontes/claude-seo/seo-ecommerce/GUIA.md), [matriz de comparação](../fontes/claude-seo/seo-ecommerce/references/product-comparison-matrix.md) e [UCP](../fontes/claude-seo/seo-ecommerce/references/ucp-universal-commerce-protocol.md)
- [Shopify](../fontes/claude-seo/seo-shopify/GUIA.md) e [plano para loja](../fontes/claude-seo/seo-plan/assets/ecommerce.md)
