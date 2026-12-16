# R35 GROUP round 2 — Luna (experimentalist). You see: brief + HUB DIGEST (labelled, past speakers compressed because transcript exceeded the raw-context budget) + HAIKU round-1 VERBATIM. Respond to Haiku specifically.

=== BRIEF ===
# R35-GROUPTEST ISOLATED — Luna (experimentalist)
You see ONLY this brief. No peer replies exist for you.

QUESTION (same for all seats): Stage-1b design choice. Two candidate interventions on our 100,032-param silent-direct model (parent-init, 2400 steps, bs16, 38,400 draws, TF.js/PyTorch-parity pending):
I1 PER-DIGIT AUXILIARY LOSS: silent MSD-direct answer + auxiliary per-digit supervision (each output digit also trained as its own classification subtask / digit-position losses reweighted).
I2 FULL-TRACE SUPERVISION: B1 LSD scratchpad with full-trace loss (every trace+answer position trained every draw, matched draws) — our a3 arm failed at 1.10% under single-position loss (~2.3-2.6x diluted); full-trace removes dilution.
DATA (verified, banked):
- Silent direct pooled exact 32.92% (a1), 32.09% (a2); seed SD 20.2pp; 95% t-interval on pooled mean ~[8%,58%].
- Failure slice (a1-s53, local replication exact): no-carry 71.3% exact | tens-carry-only 68.4% | units-carry-only 51.8% | both-carries 38.2%. Units-carry gaps: exact -19.5/-30.2pp. Errors dominated by +/-1 digit slips (carry misjudgment signature).
- Per-digit (a1 seed-means): hundreds 92.2%, tens 65.1%, units 49.9%. Weak seed s17 units 14.7% (near chance); strong s53 tens 67.7% is its bottleneck.
- a3 scratchpad diagnosis: carry tokens binary at 57-82% (chance 50%), digit positions at/below chance (o1 9-14%); compounding product ~1.5% vs measured traceAcc 3.02%.
- Prior council (R32): Luna mechanism = trace learned but not composed into answer (falsifier: answer acc given correct trace >=80% vs <=20%); Haiku mechanism = units lookup unwired in weak seeds (falsifier: teacher-forced units >=85% given gold prefix vs <30%).
- Stack sequence (R34): profile -> PyTorch port -> C only if >=3x left. Training-step share ~63% (M0-lite). TF.js 12.2 draws/s baseline.
ANOMALIES TO ENGAGE:
S1 Both-carries collapse (38.2%) vs tens-carry-only (68.4%): the composition is the killer, not either carry alone. Which intervention targets composition?
S2 +/-1 slip dominance: errors are near-misses in digit space. Does aux loss sharpen digit boundaries or trace supervision externalize the carry? Mechanisms differ.
S3 Weak-seed units at chance (14.7%) while hundreds 94.2%: saturation vs wiring failure — aux loss fixes wiring, trace may route around it. Which?
RULES: every claim cites a number above or searched source (URL+year); every recommendation has numeric falsifier + threshold; generic advice invalid; end with data request (the slice/measurement you most want).
DELIVER: rank I1 vs I2 (or sequence both with order), mechanism per choice tied to S1-S3, falsifier experiment w/ thresholds (matched draws, seeds, exact/per-digit targets per slice cell), cost in draws+runner-hours, FORECAST (P(chosen intervention lifts both-carries cell from 38.2% to >=55% at matched draws)), VERDICT one line, SATISFIED-YES/NO + open question. Under 1200 words. Search ON.

=== HUB DIGEST ===
HUB DIGEST (hub-summarised, NOT verbatim — transcript exceeded raw budget; originals banked in repo evidence):
LUNA-r1 (compressed): Rank I2 full-trace first, I1 second. Mechanism: both-carries 38.2% vs tens-only 68.4% = composition bottleneck; I2 supervises carry trace + removes 2.3-2.6x dilution. Falsifier: 5 paired seeds, 38,400 matched draws/arm; I2 pass = both-carries exact >=55% mean, >=4/5 seeds beat paired baseline, units >=60%, hundreds/tens targets 92%/67%, regression flags below 71.3/68.4/51.8 in other cells. Reject I2 if conditional answer accuracy given correct trace <=20% or both-carries <45%. Forecast 30%. (Cost sentence had an arithmetic mislabel — see Haiku audit below.)
ORCHESTRATOR (compressed): Rank I1 first, I2 gated second. Slice per-digit numbers (raw, from banked slice JSON): units-carry cells units-digit acc 73.5% (n396) and 74.9% (n662) vs no-units-carry 91.1%/93.1% => gaps -17.6pp/-18.2pp. Targets: both-carries >=55%, uc units-digit +15pp. Own falsifier: teacher-forced units >=85% given gold prefix kills my sequencing.
CLARIFICATIONS (hub): hundreds 92.2% = a1 SEED-MEAN; 94.2% = seed17 specifically (perDigit[0]). Both correct. -30.2pp = tens-only->both gap (68.4->38.2); -19.5pp = no-carry->units-only gap (71.3->51.8); different baselines, both correct.
OPEN DISAGREEMENT: ranking — Luna I2-first vs Haiku+Orchestrator I1-first (gated by zero-draw teacher-forced check). Haiku's full reply follows verbatim; engage it specifically: audit his zero-draw gate + additive decomposition (interaction penalty 10.7pp, units-carry 59% of drop), steelman one Haiku claim, kill one with a numeric falsifier, state whether you move your ranking/forecast and why.
=== HAIKU group-r1 reply (verbatim) ===
**Ranking: I1 first, gated by a zero-draw check; I2 second.** I agree with Luna that the composition failure is the central problem, but I disagree that I2 is the better first test. The both-carries cell is 38.2%, and the scratchpad arm that would become I2 is at 1.10%, so I2 has to clear a much larger gap before it can test composition at all.

## Checking Luna's arithmetic

- **Correct:** Both-carries 38.2% vs tens-carry-only 68.4% is a 30.2pp gap. The target of 55% is a 16.8pp lift. The 192,000 draws for one arm at 12.2 draws/s is 15,738 s, or about **4.37 runner-hours**. The 13.1-hour total equals I2 at its 2× cap (8.7h) plus the baseline (4.4h).
- **Mislabel:** Luna writes that the 384,000-draw I2-plus-baseline test takes "about 4.4 runner-hours." That figure is for one arm only. At 1× throughput, both arms take **8.7 hours**. The 13.1-hour total is right, but that sentence is wrong.
- **Unverified:** The orchestrator's "units-digit −17.6pp in uc cells" does not appear in the brief. I cannot audit it until the raw slice table is posted.
- **Discrepancy:** The brief gives hundreds as 92.2% in the a1 seed means but 94.2% in S3. One of these is probably the weak-seed figure. I need that cell identified before using either.

## Steelmanning Luna's I2 case

Luna's strongest point is the dilution argument. The brief says a3 was diluted roughly 2.3–2.6× under single-position loss, so its 1.10% may partly reflect how little the trace was trained, not a dead end for full-trace supervision. Full-trace is also the only candidate that supervises the answer conditioned on the carry tokens, which is the composition step S1 asks about. I2 is the right candidate to test composition in principle.

## Killing Luna's "sharper test" claim

Luna argues I2 is the sharper test because the 30.2pp both-carries gap is large. That gap is between two cells of the silent model, which has no trace at all. It shows that carry composition is hard for silent direct, not that an externalized trace will fix it.

The falsifier is the starting point. Silent direct pools at 32.9% exact overall. The a3 scratchpad is at 1.10%, a 31.8pp deficit before any carry cell is considered. **If I2's both-carries end-to-end accuracy is still below 20% after one matched run, the I2 path is closed for this architecture**, regardless of trace-token accuracy.

## Stage-1b design

**Mechanism tied to the anomalies:**

- **S1 (composition):** Additive prediction from the single-carry cells gives 71.3 − 2.9 − 19.5 = **48.9%**. The observed 38.2% leaves an **interaction penalty of 10.7pp**. I2 is the only candidate that targets this directly, since it conditions the answer on carries. I1 does not.
- **S2 (±1 slips):** Per-digit auxiliary loss should sharpen the digit decision boundary and reduce ±1 slips if they come from unsharp digit heads. If the slips are carry misjudgments, I1 will not fix them, and that is the case I2 addresses.
- **S3 (s17 units at 14.7%, hundreds high):** This pattern argues for wiring failure over saturation. Saturation would pull all positions down together, but the hundreds head is intact while the units head is at chance. I1 targets the units head directly, so S3 is the main reason I rank I1 first.

**Zero-draw falsifier (run before any training):** On the existing a3 checkpoint, measure units accuracy given the gold trace prefix on s17.

| Teacher-forced units accuracy (s17, given gold prefix) | Reading | Action |
|---|---|---|
| ≥85% | Wiring is intact; exposure/order is the problem | Skip I1, move to I2 (Luna's branch) |
| <30% | Units lookup is unwired | Run I1 |
| 30–85% | Ambiguous | Run I1 and I2 on the same seeds |

**Primary run (I1):** Five seeds matching a1, 38,400 draws each, reusing the a1 baseline only if draw order matches. Preregistered targets:

- Both-carries exact ≥55% (mean), with at least 4/5 seeds beating their paired baseline.
- Units overall ≥60%.
- s17 units ≥40%, which is a 25pp rescue from 14.7%. If s17 units stays below 30% and both-carries stays below 45%, I1 is rejected for wiring.
- No-carry, tens-only, and units-only exact at or above 71.3%, 68.4%, and 51.8%. Any drop below these is a regression flag.

**Cost:** I1 is 192,000 draws, about **4.4 runner-hours** at 1× throughput. Auxiliary loss adds overhead, so the planning cap is 8.7 hours. If I1 fails, I2 adds another 192,000 draws and 4.4–8.7 hours. Full sequence: 384,000 draws, 8.7–17.4 runner-hours depending on which arms run.

**Forecast:** **P(I1 lifts both-carries from 38.2% to ≥55% at matched draws) = 0.18.** For I2, the figure is **0.15**. With seed SD 20.2pp, the standard error of a 5-seed mean is about 9.0pp, so 55% sits roughly 1.9 standard errors above the current cell. Both values are my estimates.

**VERDICT:** Run the zero-draw teacher-forced check on a3 first. If it lands below 30%, run I1; if it lands at or above 85%, skip to I2. Kill I2 if its both-carries end-to-end is below 20% after one matched run.

**SATISFIED: NO.** The ranking differs from Luna's, and the hundreds figure and the orchestrator's −17.6pp both need to be verified before the group agrees on numbers.

**Open question:** Does the both-carries units accuracy stay low even when the carry tokens are teacher-forced to gold?

**Data request:** Units accuracy in the both-carries cell, split by gold carry tokens (teacher-forced), for s17 and s53. That split tells us whether the 10.7pp interaction penalty comes from carry misjudgment or from units composition, and it decides between I1 and I2.

I am not a statistician, so treat the t-interval and the standard-error figures as a rough check rather than a formal analysis.
=== END ===
Close with VERDICT (ranking + whether it moved), FORECAST, SATISFIED-YES/NO + open question. Under 1200 words.