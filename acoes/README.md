# Equipa de análise de ações e portfólio

Segunda equipa deste repositório, independente das apostas. Perfil misto: núcleo de longo prazo (ETFs e ações de qualidade) mais uma parte tática.

## Dados
- `acoes/dados/posicoes.csv`: mantido pelo utilizador. Colunas: ticker, nome, tipo (acao/etf), bolsa, moeda, quantidade, preco_medio, preco_atual, sector, bolsa_bucket (`nucleo` ou `tatico`).
- `acoes/dados/config.json`: limites de risco e alvos do portefólio.
- `acoes/relatorios/AAAA-MM-DD.md`: relatórios gerados.

## Agentes (`.claude/agents/`)
| Agente | Papel |
|---|---|
| `acoes-fundamental` | Valuation, qualidade do negócio, balanço, resultados. |
| `acoes-noticias-macro` | Notícias, resultados trimestrais, juros, inflação, ciclo, catalisadores. |
| `acoes-risco` | Concentração, correlação, sector, moeda, drawdown; corre `scripts/portfolio.py`. |
| `acoes-estrategia` | Decide compra/reforço/manter/reduzir/vender e o tamanho, a partir dos pareceres dos outros. |

O orquestrador (a sessão principal) lança os três analistas em paralelo, junta os pareceres e passa-os ao `acoes-estrategia`. Skill: `revisao-portfolio`.

## Regras
1. Nunca garantir retornos. Falar em cenários e probabilidades.
2. Não é aconselhamento financeiro personalizado; a decisão e o risco são do utilizador.
3. Nunca inventar preços, múltiplos, resultados ou notícias. Tudo com fonte e data; o que não foi verificado diz-se.
4. Respeitar `acoes/dados/config.json`. Nenhuma recomendação pode violar os limites.
5. Cada recomendação tem tese, o que a invalida (gatilho de saída), horizonte e tamanho.
6. Sem convicção, a resposta é "manter / não fazer nada".
7. Só dinheiro que o utilizador pode perder; nada de alavancagem ou derivados sem pedido explícito.
