CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-989) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9309 / 51.79% |
| reqAUC@200,60% from 324 pool | 0.6675 (r0.292) | 0.5855 |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| GCperiod(2y) base30 | 0.5734 | nulls .5144-.5847 (inside band) |
| Structural ceilings (exact 324 pool) | result |
| oracle stop-veto (non-causal upper bound) | 320.2/yr WR47.42 PF1.009 (12.6pp short) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 DD11.06 test46.78 |
| 603 >=200/yr configs (unfiltered sweep) | best WR48.47%, PF0.893, 0 pass |
| Other falsified deltas (exact 324 pool) | result |
| HR986 Luna prior-4bar align | 6.03/yr WR50.4 PF0.791 AUC.5033 null .4978-.5029 |
| HR986 Haiku ATR14 pct20d>=.5 | 191.75/yr WR46.28 PF0.745 AUC lift 0.000 |
| HR987 Luna footprint confirm | best 16.21/yr WR47.32 PF0.813 AUC.5034 null .5020 |
| HR988 Luna London auction gate | 317.69/yr WR46.31 PF0.834 AUC.5006 null .5020 |
| HR989 Luna post-release 5m veto | 323.43/yr WR46.49 PF0.833 n25 vetoed |
| HR989 Haiku prior-UTC-day CLR gate | 1.25/yr n26 WR0 PF0 AUC.5000 |
| DST 16:59 NY flat (unshippable) | PF +0.102 [HR973 R], +.035@324, +.028@1082 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending, no live funds.
CORRECTIONS: GC base inside null band; base30 +.0012 marginal; "PF +.102 [HR973 R]" = PF 1.861->1.963; 603-row = unfiltered sweep, HR977 = GBDT-filtered subset.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; even an oracle stop-veto leaves WR 12.6pp short; all tested causal axes fail Goal C."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.