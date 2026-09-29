---
name: revisao-portfolio
description: Revisão do portefólio de ações e ETFs com a equipa de agentes (fundamental, notícias/macro, risco, estratégia). Usar quando o utilizador pede análise do portefólio, de um ticker, ou ideias de compra/venda de ações.
---

# Revisão do portefólio

Lê `acoes/README.md` e `acoes/dados/config.json`. Responde em português de Portugal.

1. **Dados:** lê `acoes/dados/posicoes.csv`. Se estiver vazio, pede ao utilizador as posições. Se faltar `preco_atual`, obtém-no com WebSearch/WebFetch (com fonte e data) ou pede-o; nunca inventes.
2. **Escopo:** portefólio inteiro (semanal/mensal), um ticker, ou ideias novas (watchlist).
3. **Em paralelo** (uma única mensagem com várias chamadas):
   - `acoes-fundamental` com os tickers relevantes (as maiores posições, as táticas e as ideias novas);
   - `acoes-noticias-macro` com os mesmos tickers;
   - `acoes-risco` (corre `scripts/portfolio.py`).
4. **Decisão:** passa os três pareceres ao `acoes-estrategia`.
5. **Validação:** passa as propostas ao `acoes-risco`. Recusas voltam ao estratega uma vez; o que continuar recusado sai.
6. **Relatório:** grava `acoes/relatorios/AAAA-MM-DD.md` com: resumo do portefólio, macro, ações propostas (tabela), risco, riscos/incertezas e "o que não foi verificado". Termina com: "Não é aconselhamento financeiro. Investir envolve risco de perda. Nenhum retorno é garantido."
7. Commit e push de `acoes/`.
