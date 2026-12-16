# R35-GROUPTEST GROUP round 1 — Luna (experimentalist)
You are FIRST speaker in a group transcript. Peers will see your reply verbatim and respond to it. Commit to numbers.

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
