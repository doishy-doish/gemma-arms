CAP 2500. PASSBAR: ONE falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (paymaster, immutable): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Others=lower bounds (HR963).
| HR979 measured (core, 20.7y) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR | 46.48% | 53.09% |
| EXTREME_324 b / breakevenWR | 0.9555 / 51.14% | 0.9309 / 51.79% |
| reqAUC @200/yr,60% from 324 | 0.6675 | 0.5855 |
| HR973 R WR / b / breakeven | 62.24% / 1.1317 / 46.91% | 64.80% / 1.1503 / 46.51% |
| EXTREME_1082 reqAUC | 0.5497 | 0.5313 |
| STOP n=187 mean | -2.862% | med -2.759%, max -2.583% = -2.5%-0.08%-slip |
| roll n=6532 | +0.0161% avg, WR 47.76% | 97.2% of exits |
| OANDA gaps | 20Z->22Z 2045, 21Z->23Z 1054 | resume 22Z 1704, 23Z 898; 20:45 flat at break onset |
| Luna axis (324 pool, 6724 tr, 60/40) | OOS AUC | shift null |
| base30 OHLC | 0.5246 | 0.4856-0.5132 |
| OANDA footprint 31f | 0.5113 | 0.4882-0.5165 |
| base30+footprint 61f | 0.5221 (-0.0025) | 0.4821-0.5267 |
| GC=F 1h 2y base30 | 0.5734 | 0.5144-0.5847 |
| +GC=F 6f | 0.5431 (-0.0303) | 0.5297-0.6085 |
| best >=200/yr filtered | 204/yr WR47.35 PF0.863 DD13.71 | HR977 202.8/yr WR48.99 PF0.913 |
| Closed axes | best result |
| 603 >=200/yr configs | WR 48.47%, PF 0.893, 0 pass |
| 127 instr / raw1m / HMM / direct | 48.81%@322 / AUC.519 / IC<=.015 / 34.85%@249 |
| 21.8y strict-causal exog | worse than base |
| event AUC stop/arm | .873/.924, best 50.60%@89, 48.68%@252 |
Costs already net in HR977; gross reqAUC 0.5855 vs measured 0.5246 = -0.0609 raw direction gap. Dump=[HR973 R] 14086B dffeb0d8, compile 3/3, 9/9 gates, TV backtest pending, no live funds.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; HR978 futures/footprint order-imbalance axis FALSIFIED (no incremental OOS lift: base+fp 0.5221, GC 0.5431)."
SEAT: haiku (AUDITOR/AGGREGATION). Find ONE real arithmetic/measurement error in HR979 OR ONE new falsifiable delta (not a closed axis). Use web search + thinking. Change | predicted effect | falsifier | cost | >=2 BOARD cites with URLs. Tables>=40%. Verdict LAST.
Count 739.