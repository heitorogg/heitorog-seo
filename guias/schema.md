# Dados estruturados

Servem para elegibilidade a resultados avançados e para tirar ambiguidade. Não garantem exibição nem posição.

## Processo

1. Veja o que existe **na página renderizada**: `document.querySelectorAll('script[type="application/ld+json"]')`. HTML bruto sozinho não prova ausência.
2. Escolha pelo conteúdo principal da página.
3. Marque só o que o visitante vê. Avaliação, preço ou autor invisível viola as diretrizes.
4. Um grafo coerente com `@id` estáveis é melhor que blocos soltos e repetidos.
5. Valide no Teste de resultados avançados e em validator.schema.org. Depois acompanhe no Search Console.

| Página | Tipo |
|---|---|
| Home | `Organization` (ou `OnlineStore`) e `WebSite` |
| Produto | `Product` com `Offer`; `ProductGroup` para variações |
| Categoria | `BreadcrumbList`; `ItemList` só se descreve a lista visível |
| Artigo | `Article` ou `BlogPosting`, com autor e datas reais |
| Negócio local | O subtipo mais específico de `LocalBusiness` |
| Vídeo | `VideoObject` |
| Pergunta com respostas de usuários | `QAPage` |
| FAQ da própria empresa | Texto visível basta. `FAQPage` não rende mais resultado no Google |

## Produto (modelo)

Troque tudo entre colchetes e apague o que não tiver. Nunca preencha `aggregateRating` sem avaliações reais na página.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "[url canônica]#produto",
  "name": "[nome]",
  "image": ["[url da imagem]"],
  "description": "[descrição visível]",
  "sku": "[sku]",
  "gtin13": "[ean]",
  "brand": {"@type": "Brand", "name": "[marca]"},
  "offers": {
    "@type": "Offer",
    "url": "[url canônica]",
    "priceCurrency": "BRL",
    "price": "[199.90]",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "BR",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": "[7 ou mais, igual à política]",
      "returnMethod": "https://schema.org/ReturnByMail",
      "returnFees": "https://schema.org/FreeReturn"
    }
  }
}
```

`merchantReturnDays` é número. `returnMethod` e `returnFees` devem refletir a política real. Validação local: `run schema_ecommerce_validate.py --help`.

Ao inserir JSON-LD por código, serialize com a função do framework e escape `<` como `\u003c`, para que um texto com `</script>` não quebre a página nem abra brecha.

## Aprofundar

[Guia de schema](../fontes/claude-seo/seo-schema/GUIA.md), [tipos aposentados](../fontes/claude-seo/seo-schema/references/deprecated-types-2024-2026.md), [exemplos](../fontes/marketing/schema/references/schema-examples.md), [schema local](../fontes/claude-seo/seo/references/local-schema-types.md).
