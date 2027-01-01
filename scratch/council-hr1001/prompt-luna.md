CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-1001) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9221 / 52.03% |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| HR1000 Luna 5x1m signed imb x pos | .5129 -> .5204 | lift +.0075, CI [-.0032,+.0211] |
| Oracle ceilings (NON-CAUSAL, K=4145=200/yr) | result |
| top-K by PnL from 324/yr pool (n=6724) | WR75.39 PF23.07 DD0.03 (61.64%) |
| top-K by PnL from 1082/yr pool (n=22550) | WR100 (18.38%) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 test46.78 |
| Falsified causal deltas (exact 324 pool) | result |
| HR1000 imb5 threshold gate >=0.25 | 44.15/yr WR44.48 PF0.667 |
| HR1000 Haiku 13-16 UTC session | 55.10/yr WR43.70 PF0.579 |
| HR1000 calendar-month boundary | 299.16/yr WR46.55 PF0.815 CI crosses 0 |
| DST 16:59 NY flat (unshippable) | PF +.102 [HR973 R], +.035@324, +.028@1082 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending, no live funds.
CORRECTIONS: R = realized avgLoss 0.68771% net (NOT 2.5% stop), 0.08032% cost = 0.1168R; core cost 0.08% rt + 0.4/entryPrice% slip (mean slip .00032% rt); exact ceiling ~0.01755% rt (frozen 4.58x; zero-cost WR53.09<60); oracle K=4145=200/yr; OSS fabricated tables are NOT core results; causal selection AUC is binding.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; oracle top-K proves selection power suffices, but every tested causal axis gives no Goal C path; only HR1000 5x1m imbalance shows marginal AUC lift with CI crossing zero."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.