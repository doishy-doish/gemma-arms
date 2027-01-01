CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-990) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9309 / 51.79% |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| GCperiod(2y) base30 | 0.5734 | nulls .5144-.5847 (inside band) |
| Oracle ceilings (NON-CAUSAL, diagnostic) | result |
| top-K by PnL @200/yr from 324 pool | WR75.39 PF23.07 DD0.03 (select top 61.6%) |
| top-K by PnL @200/yr from 1082 pool | WR100 (select top 18.4%) |
| oracle stop-veto @320/yr | WR47.42 PF1.009 (stop-veto family only) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 test46.78 |
| 603 >=200/yr configs (unfiltered sweep) | best WR48.47%, PF0.893, 0 pass |
| Falsified causal deltas (exact 324 pool) | result |
| HR986 prior-4bar / ATR pct gate | 6.03/yr WR50.4 PF0.791 / 191.75/yr WR46.28 PF0.745 |
| HR987 footprint / HR988 London auction | 16.21/yr WR47.32 PF0.813 / 317.69/yr WR46.31 PF0.834 |
| HR989 post-release 5m veto / CLR gate | 323.43/yr WR46.49 (21 replay removals) / 1.25/yr n26 WR0 |
| HR990 Luna USD+yield 60m veto (2y pilot) | 74.75/yr WR48.23 PF1.070 DD1.03 c2Pf0.862 |
| DST 16:59 NY flat (unshippable) | PF +0.102 [HR973 R], +.035@324, +.028@1082 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending, no live funds.
CORRECTIONS: HR989 n25 ledger vetoes=21 replay removals; net b>gross b = winner-flip composition; oracle top-K shows causal selection AUC is the binding axis.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; oracle top-K proves selection power suffices, but every tested causal axis gives no Goal C path."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.