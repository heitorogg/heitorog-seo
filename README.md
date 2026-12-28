# heitorog SEO

Skill de SEO para o Claude Code, em português e com foco no Brasil. Ela audita o site, encontra o gargalo com evidência, prioriza as correções e, quando tem acesso ao código ou à loja, corrige.

## Instalação

Precisa do [Claude Code](https://claude.com/claude-code), do Git e, para os scripts, do Python 3.11 ou mais novo.

Windows (PowerShell):

```powershell
git clone https://github.com/heitorogg/heitorog-seo.git "$HOME\.claude\skills\heitorog-seo"
```

Mac e Linux:

```bash
git clone https://github.com/heitorogg/heitorog-seo.git ~/.claude/skills/heitorog-seo
```

Abra uma sessão nova do Claude Code. Se a pasta `heitorog-seo` já existir em `skills`, renomeie ou remova a antiga antes de clonar.

Para atualizar depois, no Windows:

```powershell
git -C "$HOME\.claude\skills\heitorog-seo" pull
```

No Mac e Linux, use `git -C ~/.claude/skills/heitorog-seo pull`.

## Como usar

Chame pelo comando ou só descreva o problema:

```
/heitorog-seo auditar https://exemplo.com.br
```

> Meu tráfego caiu no mês passado, descobre por quê: exemplo.com.br

| Comando | Para quê |
|---|---|
| `auditar <url>` | Site inteiro |
| `pagina <url>` | Uma página que não rankeia ou não recebe clique |
| `queda <url>` | Tráfego ou posição caiu |
| `tecnico <url>` | Rastreamento, indexação, JavaScript, velocidade, logs |
| `migrar` | Troca de domínio, plataforma ou URLs |
| `oportunidades <arquivo>` | Analisar dados do Search Console |
| `conteudo <tema>` | Palavras-chave, clusters, pauta, briefing, revisão |
| `loja <url>` | E-commerce: categoria, produto, filtros, Merchant |
| `schema <url>` | Criar ou validar dados estruturados |
| `ia <marca>` | Aparecer em respostas de IA |
| `links <url>` | Backlinks, menções e links internos |
| `local <negocio>` | Google Maps e Perfil da Empresa |
| `escala` | Muitas páginas por template, vários idiomas |
| `plano` | Estratégia de 90 dias |

## Scripts avulsos

Rodam direto no terminal, a partir da pasta do projeto, sem instalar nada. No Mac e Linux, use `python3`.

| Script | O que faz | Exemplo |
|---|---|---|
| `gsc_insights.py` | Oportunidades, CTR baixo, canibalização e causa de queda | `python scripts/gsc_insights.py atual.csv --anterior antes.csv --marca "minha marca"` |
| `links_internos.py` | Páginas com potencial e poucos links internos | `python scripts/links_internos.py crawl-summary.json --gsc paginas.csv` |
| `logs_bots.py` | Onde Googlebot e robôs de IA gastam visitas | `python scripts/logs_bots.py access.log.gz` |
| `mapa_redirects.py` | Mapa de URLs antigas para novas | `python scripts/mapa_redirects.py antigas.txt novas.txt -o redirects.csv` |
| `priorizar.py` | Ordena achados em ondas de trabalho | `python scripts/priorizar.py achados.json` |

## Motor de coleta (opcional)

Rastreia sites, renderiza páginas e consulta APIs. O `setup` baixa dependências e o Chromium para um ambiente isolado.

```
python scripts/motor.py doctor
python scripts/motor.py setup
python scripts/motor.py run crawl_site.py https://exemplo.com.br --max-pages 200 --output crawl-summary.json
```

Sem o motor a skill funciona com o navegador e a busca da sessão, e avisa o que não foi medido.

## Estrutura

```
SKILL.md     ponto de entrada: comandos, fluxo e regras
guias/       um guia por assunto
scripts/     scripts próprios, testes e a entrada do motor
motor/       coleta: rede, renderização, APIs e validadores
fontes/      material de referência das skills de origem (em inglês)
licencas/    licenças de terceiros
```

Os guias e scripts apontam para esses caminhos; não renomeie as pastas.

## Testes

```
python scripts/test_scripts.py
```

## Dados e segredos

Não coloque chaves, tokens nem exports de clientes neste repositório.

## Licença e créditos

[MIT](LICENSE). Inclui material de [claude-seo](https://github.com/AgriciDaniel/claude-seo) e [marketingskills](https://github.com/coreyhaines31/marketingskills), também MIT. Detalhes em [NOTICE.md](NOTICE.md).
