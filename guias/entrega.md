# Entrega

Escreva para quem decide. Uma página resolve a decisão; o resto é apoio.

## Relatório

```
# SEO: <domínio>, <data>

## Conclusão
<gargalo em uma frase> <consequência para o negócio>

## Faça primeiro
1. <ação>: <por quê, com o número medido>
2. ...
3. ...

## Achados
<por onda>

## O que não foi medido
<item>: <o que falta para medir>

## Como a coleta foi feita
<páginas, datas, ferramentas, limites>
```

Sem nota de 0 a 100, a não ser que peçam. Se pedirem, use a do módulo de auditoria, explique que é interna e não pontue o que não foi medido.

## Achado

Formato aceito por `priorizar.py`:

```json
{
  "id": "T1",
  "titulo": "Categorias paginadas apontam canonical para a página 1",
  "evidencia": "12 de 12 categorias testadas, ex.: /tenis?page=2 (medido em 28/12)",
  "acao": "Canonical para si mesma em category.tsx",
  "medir": "Produtos da página 2 em diante com última visita do Googlebot em 30 dias",
  "impacto": 4, "confianca": 0.8, "esforco": 2,
  "bloqueia_indexacao": false,
  "depende_de": []
}
```

- **Impacto**: 5 afeta a receita principal; 3 afeta um template ou grupo; 1 é acabamento.
- **Confiança**: 0,9 medido com causa clara; 0,6 observado; 0,3 hipótese.
- **Esforço**: 1 até duas horas; 3 alguns dias; 5 semanas ou outra equipe.

## Kit de correção

Para cada item da primeira onda: arquivo ou tela, trecho pronto, como testar, como desfazer. Só fatos confirmados. O que depende do cliente vai em "A confirmar", nunca preenchido por suposição.

## Plano de 90 dias

| Fase | Foco | Sai com |
|---|---|---|
| Dias 1 a 15 | Medição, acesso, indexação | Linha de base e bloqueios resolvidos |
| Dias 16 a 45 | Páginas que já rankeiam e dão dinheiro | Primeiro lote melhorado, links internos |
| Dias 46 a 75 | Páginas que faltam, com novidade própria | Categorias e comparações no ar |
| Dias 76 a 90 | Autoridade, leitura dos resultados | O que ampliar, parar e testar |

Para cada tarefa: responsável, capacidade real por semana, dependência, indicador e data de checagem. Corte o que não cabe na capacidade. Modelos por setor em [`../fontes/claude-seo/seo-plan/assets/`](../fontes/claude-seo/seo-plan/GUIA.md).

## Relatório visual

`run google_report.py --help` gera HTML e PDF em inglês a partir do `audit-data.json`; o formato está em [entregáveis](../fontes/claude-seo/seo-audit/references/audit-deliverables.md). Para o cliente brasileiro, prefira o relatório em português acima.

## Antes de entregar

- Todo número tem fonte e data?
- Algum "não encontrado" é, na verdade, "não consegui olhar"?
- A primeira ação ataca o gargalo?
- Quem recebe consegue executar sem perguntar?
- Está marcado quando reavaliar?
