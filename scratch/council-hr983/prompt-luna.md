CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (paymaster): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds (HR963).
| Exact-core math (20.7y, HR979-983) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9309 / 51.79% |
| reqAUC@200,60% from 324 pool | 0.6675 (r0.292) | 0.5855 |
| cost ladder cm=0/1/2/3 PF | 1.051 / 0.833 / 0.665 / 0.538 | reqAUC .5855/.6676/.7561/.8101 |
| exits | 6532 roll +0.0161% net, 187 stop -2.8623%, 5 trail +1.7477% = 6724 | 97.14% rolls |
| session gaps | 20Z->22Z 2045, 21Z->23Z 1054 | 20:45 flat 14m/74m early vs 16:59-17:05 NY |
| Same-period test results | base OOS AUC | +new axis / delta |
| full20.7y base30 | 0.5246 | shift nulls 0.4856-0.5132 |
| + footprint 31f | 0.5246 | 0.5221 / -0.0025 FALSIFIED |
| full20.7y base30 (HR980 fit) | 0.5129 | shift nulls 0.4724-0.5117 |
| + US surprise x signal 10f | 0.5129 | 0.5114 / -0.0015 FALSIFIED |
| GCperiod base30 (2y) | 0.5734 | shift nulls 0.5144-0.5847 |
| + GC=F 1h 6f (+3600) | 0.5734 | 0.5431 / -0.0303 FALSIFIED |
| Closed axes | best result |
| 603 >=200/yr configs | WR48.47%, PF0.893, DD16.30%, 0 pass |
| 127 instr / 1m seq / HMM / direct | 48.81%@322 / AUC.519 / IC<=.015 / 34.85%@249 |
| 21.8y strict-causal exog | worse than base |
| event AUC stop/arm | .873/.924, best 50.60%@89, 48.68%@252 |
| DST 16:59 NY flat diag (unshippable) | PF +0.102 R, +0.035 @324, +0.028 @1082 | FALSIFIED |
| silver shock veto 2.5sigma | 271.5/yr WR46.40 PF0.864 DD16.48 test44.79 | FALSIFIED (placebo PF.824-.840) |
| best >=200/yr filtered (HR977) | 202.8/yr WR48.99 PF0.913 DD11.06 test46.78 | 0 Goal C pass |
Dump=[HR973 R] 14086B dffeb0d8, compile 3/3, 9/9 gates, TV backtest pending, no live funds. BOARD corrigenda: scratch/council-hr981/BOARD-corrigendum.md.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs explain 0.0820 AUC but even gross req 0.5855 vs measured 0.5246; every tested causal axis (footprint, GC=F, macro surprises, DST flat, silver veto) gives zero/negative OOS lift."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not a closed axis, not repeat of footprint/GC/surprise/silver/DST). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites with URLs. Tables>=40%. Verdict LAST.
Count 739.