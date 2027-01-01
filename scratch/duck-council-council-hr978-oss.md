CAP 2500. PASSBAR: ONE discussion delta, >=2 BOARD cites, condition-for-success, tables >=40%. Verdict LAST.
FROZEN Rule 46 (paymaster, immutable): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Others = lower bounds (HR963).
| Receipt (20.7y; *=TV) | cad/yr | WR | PF | DD | net |
|---|---:|---:|---:|---:|---:|
| HR922* | 4.38 | 62.64% | 1.741 | 0.23% | +12.43 |
| HR970 Q | 4.44 | 66.30% | 2.557 | 0.47% | +28.51 |
| HR973 R shipped | 9.46 | 62.24% | 1.861 | 0.91% | +38.72 |
| EXTREME_324 | 324.44 | 46.48% | 0.833 | 22.00% | -191.92 |
| EXTREME_1082 | 1081.9 | 46.61% | 0.841 | 57.24% | neg |
| Payoff HR977 | b | breakevenWR | needWR>60 | exit mix |
| R | 1.132 | 46.91% | +13.52pp | 179 rolls 66.5%WR |
| EXTREME_324 | 0.955 | 51.14% | +13.52pp | 97.2% rolls +0.016%, stops -2.862% |
| Select @200/yr | retain | AUC req | r req | OOS GBDT AUC |
| from 324 pool | 61.64% | 0.6675 | 0.292 | 0.5262 |
| from 1082 pool | 18.49% | 0.5497 | 0.088 | 0.5075 |
| Closed axes | best result |
| 603 >=200/yr configs | WR 48.47%, PF 0.893, DD 16.30%, 0 pass |
| DD budget HR973 | 0 all-bound configs spend DD 2.0-2.49 |
| 127 instr / raw1m / HMM / direct reward | 48.81%@322 / AUC.519 / IC<=.015 / 34.85%@249 |
| 21.8y strict-causal exog (+86400s) | worse than base |
| stop/arm event AUC .873/.924 | best combined 50.60%@89, 48.68%@252 |
Binding axis: causal conditional direction accuracy under Rule46 payoff. Dump=[HR973 R] compile 3/3; TV backtest pending; 9/9 gates; no live funds.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Under frozen Rule46 cadence and DD are free; only causal direction at 200+/yr binds; measured AUC 0.5262 vs required 0.6675; closed axes at or below nulls."
SEAT: oss (MECHANIST). DISCUSS DATA ONLY (no tests this turn). Use web search + thinking. State binding invariant+boundary in one sentence. Given 97.2% roll exits avg +0.016% vs stops -2.862% and ~252 UTC settlement days/yr, is WR>60% at >=200/yr achievable by any causal predictor on this payoff? Name mechanism or exact invariant to surrender. ONE delta with condition-for-success, falsifier, cost, >=2 cites. Tables>=40%. Verdict LAST.
Count 739.