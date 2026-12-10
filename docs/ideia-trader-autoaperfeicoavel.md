# Ideia: sistema auto-aperfeiçoável (post "seb.ai", 8 slides)

Origem: carrossel do Instagram "I built a self-improving AI trader with Grok" (seb.ai). O último slide é um pedido de comentário ("EVOLVE") para enviar o guia. O post não traz código nem resultados, só a arquitetura. Isto é a transcrição e a adaptação ao Cris.

## Transcrição (slides 1–8)

1. **I built a self-improving AI trader with Grok.** Projeto "AI Trading Desk", 6 agentes, versão 2.0. Ciclo: Trade → Analyze → Learn → Improve. Agentes: 01 Scout, 02 Trader, 03 Risk, 04 Critic, 05 Evolver, 06 Validator. Saída: estratégia em melhoria contínua. Mercados: cripto, ações e FX. Modo: paper ou live.
2. **Most trading bots follow rules. This one learns from its mistakes.**
   - Bot tradicional: estratégia fixa, repete as mesmas regras, precisa de atualizações manuais.
   - Trader auto-aperfeiçoável: regista cada operação, analisa os erros, propõe e testa regras novas.
3. **3 AI agents handle the market** (camada de trading, modo live/paper).
   - 01 Scout: analisa dados de mercado e encontra possíveis setups.
   - 02 Trader: avalia setups e gera sinais.
   - 03 Risk: controla exposição, tamanho da posição e limites de drawdown.
   - Saída: operações controladas.
4. **3 more agents figure out what went wrong** (camada de aprendizagem).
   - 04 Critic: revê todas as operações, ganhos e perdas.
   - 05 Evolver: propõe melhorias à estratégia com base nos dados.
   - 06 Validator: faz backtest das alterações antes de irem para live.
   - Entrada: histórico de operações. Processo: analisar → melhorar → testar. Saída: melhor estratégia (se válida).
5. **Every trade becomes a new data point.** Ciclo: 01 Trade → 02 Analyze → 03 Learn → 04 Backtest → 05 Validate → volta ao Trade. Contínuo e automático.
6. **It doesn't just change its strategy. It tests it first.** Versões V1.0 (base), V1.1 (melhores entradas), V1.2 (filtra más operações), V1.3 (testada e aprovada). Teste: backtest antes de live. Métricas: win rate, drawdown, nº de operações. Regra: só se implementa se melhorar a versão anterior.
7. **Grok can change the strategy. But not the risk rules.**
   - 01 Max exposure: limita o tamanho da posição e o risco total.
   - 02 Max drawdown: pausa automaticamente se as perdas atingirem o limite.
   - 03 Test before deploy: todas as alterações são testadas em backtest primeiro.
   - 04 Human approval: o utilizador revê e aprova as atualizações antes de live.
8. **I put the entire self-improving trader into one blueprint.** Inclui 6 agentes, arquitetura completa, prompt mestre, sistema de backtest e gestão de risco. Pede o comentário "EVOLVE" para enviar o setup.

## O que o Cris já tem e o que falta

| Ideia do post | No Cris |
|---|---|
| Scout | `estatistica-dados` (varredura de valor, `odds.py`) |
| Trader | analistas por desporto (`analista-tenis`, etc.), só como filtros |
| Risk | `gestao-risco` e `gestao-banca` (stake máxima, Kelly 1/4, stop-loss) |
| Critic | só parcial: `banca.py avaliacao` (CLV, Brier) e `docs/memoria.md` |
| Evolver | **não existe** |
| Validator | **não existe** de forma automática (`docs/backtest.md` é manual) |
| Regras de risco intocáveis | já é a regra 3, 4, 5 e 6 do `CLAUDE.md` |
| Aprovação humana | já existe: só o utilizador retoma depois do stop-loss |

## Proposta de aplicação (se quiseres avançar)

1. **Critic** (novo subagente, só leitura): depois de cada lote de resultados liquidados, lê `dados/recomendacoes.csv` e `dados/apostas.csv` e escreve em `docs/memoria.md` as falhas recorrentes (por exemplo, azarões em Challengers com CLV negativo, ou fecho do consenso a mexer contra nós).
2. **Evolver:** propõe uma alteração de **parâmetros** em `dados/config.json` (limiares de EV, ajuste por tipo de torneio). Não altera código nem as regras invioláveis.
3. **Validator:** corre a proposta sobre o histórico (`docs/backtest.md`, CLV e Brier) e só deixa passar se bater a versão atual, com amostra mínima (≥ 100 recomendações com fecho). Antes disso, nada muda.
4. **Versões:** guardar cada versão de `config.json` no git com uma linha em `docs/memoria.md` (V1.0, V1.1, ...), para reverter se o CLV piorar.
5. **Aprovação humana:** nada vai para o plano diário sem o utilizador dizer que sim.

## Cuidados

- Com poucas apostas, "aprender com os erros" é sobreajuste: o resultado de uma aposta é ruído, o sinal é o CLV. O Critic deve olhar para o CLV e não para ganhou/perdeu.
- As regras de risco e de jogo responsável ficam fora do alcance do Evolver, como no slide 7.
- Isto não garante lucro. O post também não mostra resultados reais.
