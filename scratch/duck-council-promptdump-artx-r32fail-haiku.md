# R32-FAILAUTOPSY — Haiku (auditor; every claim audited against a number)
You are the auditor seat. Your job is NOT to summarize: it is to audit each failure claim against the numbers, call out artifacts (majority-class, independence illusions, seed lottery), and state what would falsify your own reading.

SETUP (verified, all numbers from banked receipts)
Char model 100,032 params, ctx32, parent-init SHA 8edc86a2aaff9b39f3922e84ba370edf0beafc98e4f7dd718c6842f83bf30b9c, TF.js, 2400 steps, bs16, packRow = 1 target position/row (38,400 target draws/seed). a1 = silent MSD-direct answer only. a2 = a1 + cellbalanced sampler. a3 = B1 LSD scratchpad (digit,carry-out)x2 then '=' then answer; single-position loss over full trace+answer.
EVAL: primary 1200 clusters, 4764 oriented items, larger operand >=50, pair-disjoint from training, both orientations, exact=all answer digits right. Strata: 664 clusters sum>=100, 536 sum<100. Training stream 3850 pairs: 1836 sum>=100 (47.7%), units-carry needed in 1742 (45.2%).
RESULTS exact% @2400 (perDigit MSD=[hundreds,tens,units]%, ckpt@600/@1200 exact%):
a1 pooled 32.92 (7842/23820): s17 9.0 [94.2,63.5,14.7] ck0.3/4.0 | s31 29.0 [89.0,64.7,46.3] | s47 19.9 [91.9,59.2,35.1] ck1.0/7.0 | s53 58.1 [93.1,67.7,84.2] | s67 48.6 [93.0,70.2,69.2]
a2 pooled 32.09 (7644/23820): s17 24.0 [95.6,70.9,33.3] | s31 24.6 [92.7,61.7,38.9] ck1.3/8.0 | s47 21.0 [92.3,64.7,32.2] | s53 22.7 [93.0,70.1,33.0] | s67 68.1 [94.4,81.4,83.8] ck4.0/4.3
a3 pooled 1.10 exact. traceAcc: s17=s31=3.02% (144/4764), s47 52 ok, s53 64, s67 50. Per-position trace acc [o0,c1,o1,c2]: s17 [22.1,79.2,13.6,64.8], s31 [25.7,76.3,12.2,67.1], s47 [10.8,62.1,9.5,64.0], s53 [13.5,81.6,8.8,65.8], s67 [11.8,56.9,11.8,72.5]. a3 units-digit acc 9.8-25.2%.
Invalid/format rate ~0.000 in all 15 cells: failures are wrong digits, never malformed output. HR-081 baseline (same eval, same parent): 0/4764 all arms.
ANOMALIES YOU MUST ENGAGE (pick the one that most surprises you and explain it mechanistically):
A1 units collapse only in weak a1 seeds (s17 units 14.7% while hundreds 94.2%) vs tens bottleneck in strong seeds (a1s53 tens 67.7% < units 84.2%). Why would the FIRST-computed digit fail in weak seeds but the MIDDLE digit bottleneck strong ones?
A2 late cliffs: a2s67 4.3%@1200 -> 68.1%@2400; a1s53/a1s67 similar jumps; others gradual. Ignition timing mechanism?
A3 hundreds digit 89-96% in EVERY cell incl. 9.0%-exact s17. Learned, or majority-class artifact (55% of eval clusters are sum>=100 so gold hundreds=1 majority)?
A4 sampler a2 ~= a1 pooled (-0.83pp) yet best seed flips a1->s53(58.1) vs a2->s67(68.1). Sampler effect or pure seed lottery?
A5 a3 learned carry tokens (c1 57-82%) but o1 (second output digit) at chance 9-14%, o0 partial 11-26%. Explicit trace taught carries but not digits — why?
A6 exact error mass: with per-digit ~[93,68,84] (a1s53), independence would predict exact ~53% vs actual 58.1% (positive correlation). Where do joint failures concentrate?

ANTI-GENERALIST RULES (violations = your reply is discarded):
R1 Every hypothesis cites >=1 exact number above. No number, no claim.
R2 Every hypothesis carries a falsifier runnable on EXISTING bins/data or one named new run, with a numeric pass/fail threshold.
R3 Generic advice (more data / bigger model / more steps) without a number and mechanism is invalid.
R4 There is always more data: name exact per-item slices computable from the saved bins today (e.g. accuracy split by units-carry-needed, by tens-carry, by sum>=100, by orientation, by operand digit patterns, error-digit confusion) and state what decision each slice changes.
QUESTIONS:
Q1 Rank the causes of the remaining ~67% a1/a2 failures. Cite numbers per cause.
Q2 Your most-surprising anomaly (A1-A6 or your own): mechanism, and what observation would prove you wrong.
Q3 Top hypothesis falsifier: exact experiment + threshold.
Q4 Data request: the single slice you most want computed, and what you will conclude from each possible outcome.
Q5 Stage-1 prediction (TF.js full-trace a3 matched-draws + fresh-init a1 control, 2400 steps): which failure causes survive it? FORECAST (strict: pooled a3>=20% and trace>=50%) as % with interval.
Q6 What evidence would flip your VERDICT?
Close with: VERDICT (dominant failure cause, one line), FORECAST section, SATISFIED-YES or SATISFIED-NO + the one question you still need answered. Under 1200 words. Search is ON: cite sources for any external claim (e.g. MSD-vs-LSD computation order in transformers, grokking/ignition dynamics, digit-position curricula) — parametric generalities without a citation do not count.
