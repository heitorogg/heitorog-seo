# Queda de tráfego

Descubra o que caiu antes de explicar por quê. A maioria das conclusões erradas nasce de culpar um update sem separar os cortes.

## 1. A queda é real?

- Search Console e analytics caíram juntos? Só analytics: suspeite de tag, consentimento, filtro ou mudança de domínio.
- Compare períodos de igual duração e mesmos dias da semana, e também o ano anterior. Black Friday, Natal, volta às aulas e feriados móveis distorcem.
- Dados dos últimos 2 a 3 dias estão incompletos.
- Impressões, CTR e posição não atravessam 27/04/2026 (ver [regras](regras-de-evidencia.md)).

## 2. Corte

Marca x não marca, dispositivo, país, tipo de busca, pasta ou template, consulta, data exata do início. Rode `gsc_insights.py atual.csv --anterior antes.csv --marca "..."`.

| Padrão | Causa a testar primeiro |
|---|---|
| Degrau de um dia para o outro, site todo | Deploy, robots.txt, noindex, firewall, DNS, certificado, ação manual |
| Só um template ou pasta | Mudança de template, canonical, renderização, links internos |
| Posição caiu em muitas consultas, na janela de um update | Avaliação de qualidade ou relevância; compare quem subiu |
| Posição estável, impressões menores | Demanda ou sazonalidade; confira no Google Trends |
| Posição e impressões estáveis, menos cliques | SERP mudou: AI Overview, anúncios, Shopping, vídeo, concorrente com snippet melhor |
| Caiu só marca | Demanda de marca, reputação, anúncio próprio ou de concorrente |
| Páginas sumiram | Indexação, redirecionamento, produto removido |
| Lento, por meses | Conteúdo envelhecido, concorrência, perda de links |

## 3. Prova

- Linha do tempo única: deploys, migrações, mudanças de conteúdo, updates (`run seo_updates.py`), campanhas.
- Coincidência de data é pista. Para sustentar "foi o update", mostre que o corte afetado combina e que nada técnico mudou.
- Veja Ações manuais e Problemas de segurança no Search Console. Só o dono enxerga; peça.
- Escreva o que derrubaria a sua hipótese e procure isso.

## 4. Resposta

- **Técnica**: corrija já, valide em produção, peça inspeção das URLs principais.
- **Core update**: não há conserto pontual. Compare com quem subiu, melhore ou junte páginas fracas, espere semanas ou meses. Não apague conteúdo em massa por pânico.
- **Demanda**: ajuste a meta e a pauta, não a página.
- **SERP ou IA**: dispute o formato que apareceu e meça conversão, não só clique.

Entregue: tamanho da queda em cliques, cortes que concentram a perda, causa com nível de confiança, hipóteses descartadas com motivo, plano.

Para vigiar regressões: `run drift_baseline.py <url>` antes do deploy e `run drift_compare.py <url>` depois. Regras em [comparação](../fontes/claude-seo/seo-drift/references/comparison-rules.md).
