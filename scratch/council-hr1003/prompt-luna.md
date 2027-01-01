CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-1003) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9221 / 52.03% |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| HR1000 Luna 5x1m signed imb x pos | .5129 -> .5204 | lift +.0075, CI [-.0032,+.0211] |
| Union of 31 causal axes (63f, HR984) | .5129 -> .5071 | below shift null .5166 |
| Oracle ceilings (NON-CAUSAL, K=4145=200/yr) | result |
| top-K by PnL from 324/yr pool (n=6724) | WR75.39 PF23.07 DD0.03 (61.64%) |
| top-K by PnL from 1082/yr pool (n=22550) | WR100 (18.38%) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 test46.78 |
| Recent falsified causal deltas (exact 324 pool) | result |
| HR1002 Luna rolling 3y q35 path eff | 196.14/yr WR46.96 PF0.852 AUC .5013 |
| HR1001 Haiku close location | testAUC .5011 CI includes .5 |
| Capacity ceiling (HR1002 40f GBDT d3) | OOS AUC .5240 vs req .6675; overfit .076 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending.
CORRECTIONS: R = realized avgLoss 0.68771% net (NOT 2.5% stop), 0.08032% cost = 0.1168R; cm0/cm1 share identical entryI/exitI, 445 small-winner flips give +6.61pp WR drop and b .9221->.9555; core cost 0.08% rt + 0.4/entryPrice% slip (mean slip .00032% rt, harmonic ep $1251.61); ceiling ~0.01755% rt (frozen 4.58x; zero-cost WR53.09<60); oracle K=4145=200/yr; reqAUC .6675@324 / .5497@1082.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence, DD and model capacity are free; costs + weak causal direction bind; oracle top-K proves selection power suffices, but every tested causal axis gives no Goal C path; information bottleneck not capacity."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.