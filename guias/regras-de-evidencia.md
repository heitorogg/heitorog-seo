# Regras de evidência

## Ordem de confiança

1. Dado do próprio site: Search Console, analytics, logs, página renderizada.
2. Documentação oficial (Google Search Central, Merchant Center, Bing, OpenAI, Anthropic).
3. Experimento controlado, com método publicado.
4. Estudo de correlação de fornecedor. Vale como hipótese; cite fonte e data.
5. Opinião. Não entra no relatório como fato.

Quando 2 e 4 discordam, siga a documentação e registre a divergência.

## Onde as duas fontes desta skill discordam ou envelhecem

| Tema | O que usar |
|---|---|
| Mínimo de palavras (`quality-gates.md` lista 400, 800, 1.500) | O Google não exige contagem. Use como alarme para olhar a página, nunca como defeito |
| Título de 30 a 60 e descrição de 120 a 160 caracteres | Limite visual aproximado; o corte é por pixels e o Google pode reescrever. Julgue por clareza e unicidade |
| "Trecho ideal" para IA (40 a 60 ou 130 a 170 palavras) | Heurística de leitura. Responda direto e completo; não fatie texto por contagem |
| `llms.txt`, Markdown, OKF | O Google diz que não precisa. Opcional para agentes de terceiros, com prioridade baixa. Nunca cobre como falha |
| Schema ajuda a ser citado por IA | Sem prova isolada de ganho. Faça pela elegibilidade a resultados avançados e pela clareza |
| FAQPage | Resultado avançado encerrado em 07/05/2026 para todos. Não crie esperando SERP; o existente pode ficar |
| HowTo | Encerrado em setembro de 2023 |
| Menções valem mais que links para IA | Correlação de estudo da Ahrefs. Não vira promessa nem previsão |
| Nota SEO 0 a 100 | Invenção útil de cada ferramenta. O Google não tem essa nota; prefira a lista priorizada |
| Páginas de cidade: alerta em 30, parada em 50 | Freio interno prudente, não regra do Google. O teste real é a utilidade própria de cada página |
| FID | Substituído por INP em março de 2024 |
| Velocidade de links "segura" | Não existe número |

## Datas que mudam a leitura dos dados

- **13/05/2025 a 27/04/2026**: impressões do Search Console saíram erradas, o que afetou CTR e posição. Cliques não. Não compare essas métricas entre os dois lados de 27/04/2026.
- **Dezembro de 2026**: o core update terminou em 18/12/2026, depois de começar no dia 2, e houve um spam update nos dias 8 e 9. O registro que vem no motor foi conferido em novembro; confirme datas mais novas em https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history.
- Histórico local: `motor.py run seo_updates.py --since 2026-01 --limit 500 --json`.

O que não estiver aqui e puder ter mudado, confira na documentação antes de afirmar. Se não der para conferir, diga que não conferiu.

## Rótulos no relatório

`medido` (com fonte e data), `observado` (visto na página), `inferido` (com a premissa) e `não medido` (com o que falta para medir).
