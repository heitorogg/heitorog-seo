# Visibilidade em IA (GEO, AEO)

Para o Google, aparecer em AI Overviews e AI Mode continua sendo SEO: página indexada, útil e elegível a snippet. Outros assistentes usam índices e robôs próprios. Separe três resultados:

| Resultado | Depende mais de |
|---|---|
| Ser **lido** | Acesso, HTML no servidor, índice de cada motor |
| Ser **citado** | Resposta clara, dado próprio, página que já se posiciona |
| Ser **recomendado** | Consenso em fontes de terceiros: avaliações, imprensa, listas, comunidades |

Conteúdo próprio move os dois primeiros. O terceiro exige trabalho fora do site.

## 1. Medir antes

- Monte 15 a 25 perguntas que mudam receita: problema, categoria, comparação, marca, preço. Escreva como o cliente fala, em português.
- Rode cada uma várias vezes, em conversa nova, por motor. As respostas variam; registre **frequência**, não um print.
- Anote: marca aparece, é recomendada, está correta, quais URLs são citadas, quais concorrentes surgem.
- Sem acesso aos motores, use a busca web como aproximação e rotule assim.

## 2. Acesso

`run agentic_check.py --help` ou `node "<SKILL_DIR>/fontes/marketing/ai-seo/scripts/check-ai-crawlers.mjs" <url>`.

| Decisão | Robôs |
|---|---|
| Aparecer na busca de IA | `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot` |
| Página aberta a pedido do usuário | `ChatGPT-User`, `Claude-User`, `Perplexity-User` |
| Treino de modelos | `GPTBot`, `ClaudeBot`, `CCBot`, `Google-Extended` |

Bloquear treino não exige bloquear busca. `Google-Extended` não afeta a Pesquisa. Liberar ou bloquear treino é decisão do dono. Confira também o firewall: robots liberado com 403 na CDN não adianta.

## 3. Página

- Abra com a resposta. Cada seção deve fazer sentido sozinha.
- Fatos com número, unidade, data e fonte. Preço, limite, prazo e compatibilidade em texto.
- Tabela para comparação, feita com especificações reais.
- Autor e data verdadeiros.
- Cubra as perguntas vizinhas do tema, sem criar uma página para cada variação.

## 4. Fora do site

- Mesma descrição da empresa em site, Perfil da Empresa, LinkedIn, diretórios e perfis de avaliação.
- As páginas de terceiros que os motores já citam são a primeira lista de contatos. Peça avaliação honesta, não menção comprada.
- YouTube: título, descrição, capítulos e transcrição contam mais que a imagem para quem lê texto.
- Informação errada sobre a marca: corrija primeiro a página própria que deveria afirmar o fato, depois a fonte citada.

## 5. Agentes

HTML semântico, botões e campos com nome acessível, preço e estoque visíveis sem login. `llms.txt`, WebMCP e UCP são apostas: só depois do básico e com motivo.

Nunca esconda instrução para IA em página, schema ou comentário.

## Aprofundar

- [Como a busca com IA funciona](../fontes/marketing/ai-seo/references/how-ai-search-works.md), [citação x recomendação](../fontes/marketing/ai-seo/references/citations-vs-recommendations.md), [carteira de perguntas](../fontes/marketing/ai-seo/references/prompt-portfolio.md)
- [Posição oficial do Google](../fontes/claude-seo/seo-geo/references/google-ai-optimization-guide.md), [entidade e verificação](../fontes/claude-seo/seo-geo/references/live-visibility-and-entity.md)
- [Fatores por plataforma](../fontes/marketing/ai-seo/references/platform-ranking-factors.md), [atribuição](../fontes/marketing/ai-seo/references/ai-attribution.md)
- [Prontidão para agentes](../fontes/claude-seo/seo-agentic/GUIA.md)
