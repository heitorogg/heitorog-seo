# Auditoria

## Site inteiro

1. **Escopo.** Domínio, tipo de negócio, páginas que dão dinheiro, mudanças recentes. Confirme que a versão com ou sem www e HTTPS é uma só.
2. **Coleta única**, em `<dominio>-seo/raw/`. Tudo depois lê daqui.
   - `run crawl_site.py <url> --max-pages 200 --output raw/crawl-summary.json`
   - `run sitemap_discovery.py <url> --json`
   - `run render_page.py <url> --mode auto --output raw/home.html --json`
   - `run pagespeed_check.py <url>` em um exemplo de cada template que importa
   - Search Console, se houver acesso: consultas, páginas e o par consulta + página, 28 dias e o período anterior
3. **Amostra por template**, não por página: home, categoria, produto ou serviço, artigo, institucional, busca interna, página com filtro. Um defeito de template vale um achado, com o número de páginas afetadas.
4. **Percorra os elos** do SKILL.md em ordem. Se o acesso ou a indexação falha, relate já e não gaste o relatório com títulos.
5. **Aprofunde só onde há sinal**, com o guia da área.
6. **Teste cada achado grave**: qual explicação inocente existe? Um 403 pode ser bloqueio ao seu robô e não ao Googlebot. Schema ausente no HTML pode aparecer após renderizar. Página fora do sitemap pode ser intencional.
7. **Priorize** com `priorizar.py` e escreva conforme [entrega](entrega.md).

Crawl que bateu no limite (`truncated: true`) é amostra: não afirme página órfã nem total do site.

### Verificações por elo

| Elo | Pergunta | Prova |
|---|---|---|
| Acesso | robots.txt, status, firewall e login deixam o robô entrar? O texto principal está no HTML inicial? | Crawl, logs, comparação bruto x renderizado |
| Indexação | noindex, canonical, redirecionamento e sitemap concordam entre si? | Inspeção de URL; `gsc_inspect.py` |
| Intenção | Que tipo de página domina o top 10: categoria, artigo, ferramenta, vídeo, local? | SERP do Brasil, em português |
| Conteúdo | O que os três primeiros têm que a página não tem? O que ela tem de único? | Leitura lado a lado |
| Autoridade | A página recebe links internos das fortes? E externos, contra as concorrentes? | Crawl, ferramenta de links |
| Clique | CTR abaixo do padrão do próprio site na mesma posição? | `gsc_insights.py` |
| Negócio | Há caminho claro para comprar ou contatar? | Página, analytics |

## Uma página

1. Consulta-alvo: uma principal, tirada do Search Console quando existir.
2. Está indexada, com a canônica que você quer?
3. A SERP mostra o mesmo tipo de página? Se não, a solução é outra página, não mais texto.
4. Compare com os três primeiros e nomeie **um motivo concreto** para cada um ganhar: intenção, seção que falta, atualização, formato ou links.
5. Faça a menor mudança que fecha a lacuna: responder já no começo, acrescentar a seção, apontar links internos, atualizar o que venceu.
6. Se o problema é só clique, mude só título e descrição.
7. Anote posição, impressões e cliques de partida. Reavalie em 3 a 4 semanas. Duas rodadas sem efeito indicam intenção errada ou falta de autoridade; pare de editar.

`run page_checks.py --url <url>` cobre a parte mecânica.

## Aprofundar

- [Auditoria com subagentes e formato de dados](../fontes/claude-seo/seo-audit/GUIA.md)
- [Página única](../fontes/claude-seo/seo-page/GUIA.md) e [intenção e layout](../fontes/claude-seo/seo-sxo/GUIA.md)
- [Empurrar posições 8 a 20](../fontes/marketing/seo-audit/references/rankings-push.md)
- [Títulos](../fontes/marketing/seo-audit/references/title-tags.md)
- [E-E-A-T](../fontes/claude-seo/seo/references/eeat-framework.md)
