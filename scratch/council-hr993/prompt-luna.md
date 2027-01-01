CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-993) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9309 / 51.79% |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| GCperiod(2y) base30 | 0.5734 | nulls .5144-.5847 (inside band) |
| Oracle ceilings (NON-CAUSAL, diagnostic) | result |
| top-K by PnL @200/yr from 324 pool | WR75.39 PF23.07 DD0.03 (top 61.6%) |
| top-K by PnL @200/yr from 1082 pool | WR100 (top 18.4%) |
| oracle stop-veto @320/yr | WR47.42 PF1.009 (stop-veto family only) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 test46.78 |
| Falsified causal deltas (exact 324 pool) | result |
| HR992 Luna 1m path coherence >=.35 | 1.25/yr WR34.62 AUC0.5002; lift +.0147 CI crosses 0 |
| HR993 Luna 3x1m signed-vol imbalance | 72.38/yr WR46.93 PF0.720; lift +.0053 CI crosses 0 |
| HR993 Haiku ATR14% 60d percentile | 265.77/yr WR46.97 PF0.818 below subset null |
| HR991 Luna NY 08:20-13:30 gate | 84.87/yr WR44.57 PF0.648 (R: 0 trades) |
| DST 16:59 NY flat (unshippable) | PF +.102 [HR973 R], +.035@324, +.028@1082 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending, no live funds.
CORRECTIONS: exact cost = 0.08% rt commission + 0.4/entryPrice% slip (mean 0.00032% rt, total mean 0.08032% = 0.1168R / avgLoss 0.6877%; gross-net gap 0.1117R differs by denominator drift); OSS fabricated 61.3%/PF1.032/215yr and 60.4->62.8% tables are NOT core results; causal selection AUC is binding.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; oracle top-K proves selection power suffices, but every tested causal axis gives no Goal C path."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.