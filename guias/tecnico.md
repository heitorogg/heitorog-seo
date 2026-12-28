# SEO técnico

## Rastreamento e indexação

- `robots.txt` controla rastreamento, não indexação. Para tirar do índice, use `noindex` e deixe o robô ler a página.
- Canonical é sugestão. Links internos, sitemap, hreflang e redirecionamentos precisam apontar para a mesma URL.
- Sitemap: só URLs 200, canônicas e indexáveis; `lastmod` verdadeiro.
- Um salto por redirecionamento. 301 ou 308 para o que é definitivo.
- Página removida sem substituta: 404 ou 410. Redirecionar tudo para a home costuma virar soft 404.
- Parâmetros de ordenação, sessão e rastreio não devem gerar links internos rastreáveis.

## JavaScript

Compare HTML bruto e renderizado (`run render_page.py <url> --mode auto --json`). Título, canonical, robots, texto principal, links `<a href>` e schema devem vir do servidor. O Googlebot renderiza; vários robôs de IA não. Conteúdo que só entra após clique ou rolagem não conta como garantido.

Em Next.js: metadados no servidor, `sitemap` e `robots` gerados pelo próprio framework, `notFound()` devolvendo 404 de verdade, e nada de `noindex` de preview vazando para produção.

## Desempenho

Metas no percentil 75 de usuários reais: **LCP até 2,5 s, INP até 200 ms, CLS até 0,1**. Use dado de campo (CrUX) para decidir e laboratório para achar a causa. Sem dado de campo, escreva "não medido".

- LCP: imagem principal no HTML, sem lazy, com prioridade alta e tamanho certo; servidor rápido; menos CSS bloqueando.
- INP: menos JavaScript de terceiros (chat, pixels, testes A/B), tarefas longas quebradas.
- CLS: largura e altura em imagens, espaço reservado para banner, selo e barra de frete.

Desempenho desempata; não compensa intenção errada.

## Logs

`logs_bots.py access.log* --verificar`. Procure: visitas gastas em parâmetros e arquivos inúteis, 5xx em horário de pico, páginas de dinheiro que o Googlebot quase não visita, robô de busca de IA recebendo 403. O nome do robô pode ser falsificado; use a verificação por DNS. Orçamento de rastreamento só preocupa em sites grandes ou que geram URLs sem fim.

## Migração

**Antes**
1. Lista de URLs antigas: crawl + sitemap + Search Console + páginas com links externos + logs.
2. Linha de base: cliques e posição por página, `drift_baseline` das principais.
3. `mapa_redirects.py antigas.txt novas.txt`. Revise à mão tudo que sair `revisar` e `sem_destino`, começando pelas URLs com mais cliques e links.
4. Mantenha título, H1, conteúdo e schema. Mude uma coisa grande por vez: domínio, plataforma, layout e texto juntos impedem achar a causa.
5. Homologação fechada por senha. Teste os redirecionamentos lá.

**No dia**
- Libere robots e remova `noindex`; confira canonical e hreflang no domínio novo.
- Teste 100% do mapa: um salto, destino 200.
- Envie o sitemap novo. Se mudou de domínio, use a Mudança de endereço no Search Console.

**Depois**
- Diariamente por duas semanas: 404, 5xx, indexação, cliques por template.
- Mantenha os redirecionamentos por pelo menos um ano; de preferência, sempre.
- Alguma oscilação é normal. Queda concentrada em um template é erro de migração até prova em contrário.
- Tenha plano de volta com responsável e critério.

## Aprofundar

- [Auditoria técnica em 9 categorias](../fontes/claude-seo/seo-technical/GUIA.md) e [limites dos Web Vitals](../fontes/claude-seo/seo/references/cwv-thresholds.md)
- [Checklist técnico](../fontes/marketing/seo-audit/references/technical-seo.md)
- [Arquitetura de site](../fontes/marketing/site-architecture/GUIA.md) e [plataformas e migração](../fontes/marketing/site-architecture/references/platforms-and-migration.md)
- [Sitemaps](../fontes/claude-seo/seo-sitemap/GUIA.md) e [imagens](../fontes/claude-seo/seo-images/GUIA.md)
