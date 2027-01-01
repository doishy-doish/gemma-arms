CAP 2500. PASSBAR: ONE new falsifiable delta, >=2 BOARD cites, condition-for-success, tables>=40%. Verdict LAST.
FROZEN Rule46 (HR963): $1000 OANDA XAUUSD 15m; WR>60%, PF>1, DD<2.5%, >=200 rt/yr, 0 margin; +4% arm, peak-2pp trail, 2.5% stop/0-3.9% dead zone, 20:45 UTC flat, 5% equity, L+S, 0.04%/side+2tick slip, 1 pos, no lookahead. Other Goal C = lower bounds.
| Exact-core math (20.7y, HR979-997) | net | gross(cm=0) |
|---|---:|---:|
| EXTREME_324 WR / b / breakeven | 46.48% / 0.9555 / 51.14% | 53.09% / 0.9221 / 52.03% |
| Same-period tests | base OOS AUC | +axis / delta |
| full base30 (HR980 fit) | 0.5129 | nulls .4724-.5117 (+.0012 marginal) |
| GCperiod(2y) base30 | 0.5734 | nulls .5144-.5847 (inside band) |
| Oracle ceilings (NON-CAUSAL, diagnostic) | result |
| top-K by PnL @200/yr from 324 pool | WR75.39 PF23.07 DD0.03 (top 61.6%) |
| top-K by PnL @200/yr from 1082 pool | WR100 (top 18.4%) |
| best >=200/yr GBDT-filtered (HR977) | 202.8/yr WR48.99 PF0.913 test46.78 |
| Falsified causal deltas (exact 324 pool) | result |
| HR996 Luna 3bar 1m path efficiency | 26.10/yr WR43.25 PF0.658 CI crosses 0 |
| HR997 Luna flow-efficiency | 287.68/yr WR46.18 PF0.796 lift +.0055 = delta-only |
| HR997 1m vol acceleration | 90.42/yr WR44.56 PF0.758 CI crosses 0 |
| DST 16:59 NY flat (unshippable) | PF +.102 [HR973 R], +.035@324, +.028@1082 |
Local: 20.7y OANDA 15m/1m +127 cross, footprint, Yahoo, FF cal. Dump [HR973 R], 9/9 gates, TV pending, no live funds.
CORRECTIONS: exact cost ceiling ~0.01755% rt (fine ladder cm.215 E+.00049R / cm.220 E-.00008R; frozen 4.58x; zero-cost WR53.09<60); gross breakeven corrected 52.07%->52.03% (1/(1+0.9221)); core cost 0.08% rt + 0.4/entryPrice% slip (mean .08032% = .1168R); slip 0.2 ticks/side vs frozen 2 ticks (literal extra +.00288% rt worse); OSS fabricated tables are NOT core results; causal selection AUC is binding.
STANDINGS: luna48/haiku42/gpt-oss-120b0/brave0; mistral suspended. INCUMBENT: "Cadence and DD are free; costs + weak causal direction bind; oracle top-K proves selection power suffices, but every tested causal axis gives no Goal C path."
SEAT: luna (EXPERIMENTALIST/RETRIEVER). Beat the incumbent with ONE genuinely NEW falsifiable delta (not closed; implementable from local data). Use web search + thinking. Change | predicted effect | condition-for-success | falsifier | cost | >=2 BOARD cites. Tables>=40%. Verdict LAST.
Count 739.