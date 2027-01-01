CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (paymaster): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds (HR963).
| Exact-core math (20.7y, HR979/981) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9309 / 51.79% |
| reqAUC@200,60% from 324 pool | 0.6675 (r0.292) | 0.5855 |
| HR973 R WR / b / breakeven | 62.24% / 1.1317 / 46.91% | 64.80% / 1.1503 / 46.51% |
| EXTREME_1082 reqAUC | 0.5497 | 0.5313 |
| exits | 6532 roll +0.0161% net, 187 stop -2.8623%, 5 trail +1.7477% = 6724 | 97.2% rolls |
| session gaps | 20Z->22Z 2045, 21Z->23Z 1054 | 20:45 flat 14m early summer / 74m early winter vs 16:59-17:05 NY |
| HR979-981 tested deltas (324 pool, 60/40) | OOS AUC | verdict |
| base30 OHLC | 0.5246-0.5284 | shift nulls 0.47-0.52 |
| OANDA footprint 31f / +base30 | 0.5113 / 0.5221 (-0.0025) | FALSIFIED |
| GC=F 1h 6f (+3600 lag) / +base30 | 0.4621 / 0.5431 (-0.0303) | FALSIFIED |
| US surprise x signal 10f / +base30 | 0.0521 / 0.5114 (-0.0015) | FALSIFIED (needs >=+0.010) |
| Haiku stop-fill basis | delta=0 | FALSIFIED (fills already measured) |
| Closed axes | best result |
| 603 >=200/yr configs | WR48.47%, PF0.893, DD16.30%, 0 pass |
| 127 instr / 1m seq / HMM / direct reward | 48.81%@322 / AUC.519 / IC<=.015 / 34.85%@249 |
| 21.8y strict-causal exog (+86400) | worse than base |
| event AUC stop/arm | .873/.924, best 50.60%@89, 48.68%@252 |
| best >=200/yr filtered (HR977) | 202.8/yr WR48.99 PF0.913 DD11.06 test46.78 |
Dump=[HR973 R] 14086B dffeb0d8, compile 3/3, 9/9 gates, TV backtest pending, no live funds.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs explain 0.0820 AUC but even gross required 0.5855 vs measured 0.5246; every tested causal information axis (footprint, GC=F 1h, point-in-time macro surprises) gives zero or negative incremental OOS lift."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not a closed axis, not repeat of footprint/GC/surprise). Use web search + thinking. Change | predicted effect (dose+config+scope) | condition-for-success | falsifier | cost | >=2 BOARD cites with URLs. Tables>=40%. Verdict LAST.
Count 739.