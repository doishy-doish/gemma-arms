CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-998) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9221 / 52.03% |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| GCperiod(2y) base30 | 0.5734 | nulls .5144-.5847 (inside band) |
| Oracle ceilings (NON-CAUSAL, K=4145=200/yr) | result |
| top-K by PnL from 324/yr pool (n=6724) | WR75.39 PF23.07 DD0.03 (61.64%) |
| top-K by PnL from 1082/yr pool (n=22550) | WR100 (18.38%) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 test46.78 |
| Falsified causal deltas (exact 324 pool) | result |
| HR997 Luna 15m growth surprise | 11/6724 rows lift 0.0000 perm p=1 |
| HR997 WTI 4h macro momentum | 159.18/yr WR44.83 PF0.842 lift +.0021 |
| HR997 1m vol acceleration | 90.42/yr WR44.56 PF0.758 CI crosses 0 |
| DST 16:59 NY flat (unshippable) | PF +.102 [HR973 R], +.035@324, +.028@1082 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending, no live funds.
CORRECTIONS: oracle K=4145=200/yr over 20.72y (share 4145/6724=61.64%, 4145/22550=18.38%; NOT 200 total trades); exact cost ceiling ~0.01755% rt (frozen 4.58x; zero-cost WR53.09<60); gross breakeven 52.03%; core cost 0.08% rt + 0.4/entryPrice% slip (mean .08032% = .1168R); slip 0.2 ticks/side vs frozen 2 ticks (literal extra +.00288% rt worse); OSS fabricated tables are NOT core results; causal selection AUC is binding.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; oracle top-K proves selection power suffices, but every tested causal axis gives no Goal C path."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.