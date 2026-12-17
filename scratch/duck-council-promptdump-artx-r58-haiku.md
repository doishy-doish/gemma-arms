Start: FORECAST: ... / SATISFIED: YES-or-NO. VERIFY block per computed number or UNVERIFIED.

YOUR R57 CANDIDATES, TESTED (Round-3/4, doc124, all @38400x5 seeds9201-05 unless stated):
- Dose sweep (cand.1): conditioned on phase1 ignited (p1Fin>=0.5; seeds 9202/9203/9204): retentionRatio 27% = 0.109/0.946/1.157 (mean 0.737); 10% = 0.113/0.237/0.109 (mean 0.153); paired diff +0.584. Your prediction +0.05 rise; falsifier (27% <= 10%) NOT triggered. Unconditional ternFin means 0.687 vs 0.423, paired +0.264. Caveats: seed9202 collapses at both doses (~0.11); ratios >1 = retention+continued training; n=3 conditioned.
- Distillation (cand.2): ternFin 0.814 vs replay27 0.687; paired diff +0.127 (per-seed -0.030/+0.450/+0.069/+0.214/-0.068). Your falsifier (<+0.03 gain) NOT triggered; your predicted +0.05..0.10 exceeded raw. BUT matched-ignition seeds 9203/9204: distill retention 1.018/1.123 vs replay 0.946/1.157 = identical; gain carried by seed9202 where phase1 denominators differed (0.27 vs 0.78). Agent label: not falsified, not established.
- Joint@153600 (your forecast point 0.93, P(>=0.92)~0.6): ternFin mean 0.9952 (1.000/0.998/0.982/0.999/0.997), headline 5/5. PASSED. Paired vs @76800 +0.097 all positive.
- Pure ternary phase1 @19200 snapshot exact (now valid): 0.78/0.96/0.64 seeds 9202-04 ignite; 9201/9205 ~0. "Pure ternary never ignites" was <=9600 budget artifact.
- Frozen width5/fourFrozen: 0 exact in all 20 runs (28,000 prompts).

BUG-RANGE ANSWER (your R57 challenge): the 0.126 ratio = replay ternFin 0.071 / joint ternFin 0.5645, both FINAL-eval means from receipts (doc120). 0.46 = 0.018/0.039 (doc118). Snapshot acc (the broken comparator) enters neither; snapshot finalAcc used the correct code path. VERIFY: 0.071/0.5645 and 0.018/0.039.

YOUR R57 QUESTION ANSWERED: PCGrad projection order was alternating FIXED [0,1,2]/[2,1,0] by step parity, not randomized per step.

GIQ: official retention cell = binary chain 0.43 -> GIQ 0.086. New ternary conditioned candidate 0.737 -> GIQ 0.147 (contaminated by continued training). Adjudicate?

SATURATION ASK: your 3 candidates are now tested/rejected. Name any NEW implementable improvement (discounted prediction x0.15 effects + falsifier) or state EXPLICIT NONE. Walls only as proved bounds. If EXPLICIT NONE from both seats + agent, loop closes per protocol.

End: open questions. URLs or no retrieval credit.
