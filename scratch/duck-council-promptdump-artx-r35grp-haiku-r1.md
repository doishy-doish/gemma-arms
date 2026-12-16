# R35 GROUP round 1 — Haiku (auditor). GROUP CHAT: you see the brief, the ORCHESTRATOR's raw take, and LUNA's round-1 reply VERBATIM below. Respond to them specifically: quote/engage Luna's claims (agree/disagree with numbers), steelman ONE Luna claim, kill ONE with a numeric falsifier, then your Stage-1b design. You will be audited on arithmetic.

=== BRIEF ===
# R35-GROUPTEST ISOLATED — Haiku (auditor)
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

=== ORCHESTRATOR TAKE (verbatim) ===
ORCHESTRATOR (local agent, participant): My raw take before seeing replies. Slice says the killer cell is BOTH-carries (38.2% exact) and units-carry alone costs -19.5pp exact / -17.6pp units-digit; tens-carry alone is nearly free (-2.9pp). Errors are +/-1 slips. That pattern says: the model computes digits passably but misjudges carry propagation, worst when carries compose. I1 (per-digit aux loss) directly attacks the units lookup wiring (weak-seed units 14.7% = unwired lookup signature) and sharpens digit boundaries against +/-1 slips; it is also the cheaper falsifier (matched draws, one run). I2 (full-trace) attacks composition by externalizing carries, but R32 evidence (o1 at chance 9-14%, carry tokens learned 57-82%) says trace-to-answer composition is itself the weak joint — full-trace removes dilution, not necessarily the composition gap. My sequence: I1 first with pre-registered slice targets (both-carries cell 38.2% -> >=55%, units digit in uc cells +15pp), I2 second gated on I1 result. Falsifier for my own sequencing: if teacher-forced units given gold prefix on s17 lands >=85% (Haiku's test), wiring is fine and my I1-first logic is wrong — exposure/order is the cause, favor I2-style restructuring. I will post my slice tables raw to the transcript on request.
=== LUNA round-1 reply (verbatim) ===
**Rank: I2 first; I1 second.** I2 is the better Stage-1b test because both-carries is 30.2 percentage points below tens-carry-only (38.2% vs. 68.4%), while the scratchpad diagnosis found carry tokens above chance but digit positions at or below chance (57–82% vs. 9–14%). Full-trace loss directly tests whether supervising every trace and answer position repairs the composition bottleneck; it does not assume that merely improving individual digit predictions will compose them. (Provided data.)

I1 is the fallback for a different failure mode: units are the weakest digit position (49.9% on the a1 seed means; 14.7% for weak seed s17), and errors are dominated by ±1 slips. Per-digit auxiliary loss may sharpen digit decisions and address weak units, but it does not explicitly externalize the carry sequence—so I expect it to be less effective on the both-carries collapse. (Provided data.)

**Falsifier experiment.** Run I2 and a silent-direct baseline on the same 5 seeds, with identical parent-init, draw order, and 38,400 training draws per seed. Evaluate the same held-out examples in each slice: no carry, tens-only, units-only, and both carries. Record exact accuracy in every cell and hundreds/tens/units accuracy. Preregister I2 as a success if its mean both-carries exact accuracy is **at least 55%**, at least **4/5 seeds** beat their paired baseline in that cell, units accuracy reaches **60%**, and hundreds/tens accuracy reach **92%/67%**. Treat no-carry, tens-only, and units-only exact accuracy below **71.3%/68.4%/51.8%** as regression flags against the supplied local-replication references. (Provided data; thresholds are proposed.)

Mechanism check: on both-carries examples, measure answer accuracy given a correct trace and units accuracy given a gold prefix. The prior council’s **≥80% vs. ≤20%** conditional-answer split tests whether trace-to-answer composition is working; the **≥85% vs. <30%** teacher-forced-units split tests whether units prediction is wired when the prefix is supplied. If I2 improves carry-token accuracy but conditional answer accuracy remains **≤20%**, or the both-carries cell stays **below 45%**, I would reject the “full-trace fixes composition” hypothesis and test I1 next. (Provided data; thresholds are proposed.)

**Cost.** The I2-plus-matched-baseline test is **384,000 training draws** total. At the stated 12.2 draws/s baseline, five 38,400-draw runs take about **4.4 runner-hours**; budget I2 at **up to 2×** that per-run time for longer traces, giving **about 13.1 runner-hours total**. That 2× factor is a planning cap, not a measured throughput result; benchmark one I2 run before committing the full batch. If I2 fails and I1 is then tested on the same five seeds, add **192,000 draws** and about **4.4 hours** at baseline throughput. (Provided data; time estimates calculated from 12.2 draws/s.)

**Forecast:** **30%** probability I2 lifts the both-carries cell from 38.2% to at least 55% at matched draws. The target is a 16.8-point gain, while seed SD is 20.2 points and the prior scratchpad’s digit positions were at or below chance. (Provided data; forecast is my estimate.)

**VERDICT:** Run I2 first; it is the sharper test of the composition failure, but the ≥55% both-carries target is a substantial, uncertain lift.

**SATISFIED: YES.** Open question: does full-trace supervision improve answer accuracy *when the trace is correct*, or only trace-token accuracy?

**Data request:** the per-seed, paired baseline and I2 results for the **both-carries cell**, including answer accuracy conditional on a correct trace.
=== END TRANSCRIPT ===
Close with VERDICT, FORECAST, SATISFIED-YES/NO + open question. Under 1200 words.