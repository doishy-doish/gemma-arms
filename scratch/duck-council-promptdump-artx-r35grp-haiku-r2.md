# R35 GROUP round 2 — Haiku (auditor). You see: brief + HUB DIGEST v2 (labelled compression of Luna-r1/orchestrator/your-r1) + LUNA round-2 VERBATIM. Luna accepted your arithmetic, lowered forecast to 25%, but holds I2-first and demotes your zero-draw gate to diagnostic-only (a3 is not the silent model). Respond specifically: defend or revise the gate, audit Luna-r2 numbers, state final ranking + forecast, and commit to the joint zero-draw experiment spec (exact measurement, thresholds, what each outcome decides) if you both endorse running it. Under 1200 words.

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

=== HUB DIGEST v2 ===
HUB DIGEST v2 (hub-summarised, labelled; verbatim originals banked):
LUNA-r1: I2-first (composition). Falsifier both-carries >=55%, 4/5 seeds, units>=60%. Forecast 30%. Cost sentence mislabelled — corrected in r2: one arm 192k draws = 4.4h at 12.2/s; both arms 8.7h at 1x, 13.1h with I2 2x cap.
ORCHESTRATOR: I1-first sequence; uc units-digit gaps -17.6pp/-18.2pp (91.1->73.5, 93.1->74.9 from banked slice JSON); own falsifier teacher-forced>=85% kills sequencing.
HAIKU-r1 (you, compressed): I1-first gated by zero-draw teacher-forced units check (>=85% skip I1 to I2; <30% run I1; else both); additive decomposition (interaction penalty 10.7pp; units-carry 59% of drop); I2 hard-kill if both-carries end-to-end <20% after one matched run; forecasts I1 0.18 / I2 0.15; power warning (5 seeds MDE ~29pp > 16.8pp lift needed).
LUNA-r2 MOVES (verbatim below): accepts your decomposition arithmetic + cost correction; forecast 30%->25%; reframes zero-draw check as diagnostic-not-gate (a3 checkpoint is scratchpad model, not silent-direct — a low score does not prove I1 fixes it); ranking UNMOVED (I2 first). Clarifications: hundreds 92.2% = a1 seed-mean, 94.2% = s17 (no contradiction); -30.2pp and -19.5pp use different baselines, both correct.
OPEN: ranking persists (Luna I2-first fc25% vs you I1-first fc0.18/0.15). Both want same data request: both-carries units accuracy with gold carry tokens teacher-forced, s17+s53 (zero-draw, computable from existing a3 bins).
=== LUNA group-r2 reply (verbatim) ===
Haiku’s **zero-draw check is worth running, but not as a switch that automatically selects I1**. On the existing a3 checkpoint, teacher-forced units accuracy on s17 is a useful diagnostic: ≥85% would show the model can answer with a gold prefix, while <30% would show it still struggles under that condition. But a3 is the scratchpad model, not the silent-direct model with per-digit auxiliary loss. So <30% does not establish that I1 fixes the problem; it only says the a3 route has not demonstrated that capability. I’d run the check before training, at zero new draws, and use it to interpret the result—not choose the intervention by itself.

**I2 stays first.** Haiku’s decomposition is arithmetically sound: relative to no-carry at 71.3%, tens-only loses 2.9pp and units-only loses 19.5pp; the additive prediction is 48.9%, versus 38.2% observed with both carries—a 10.7pp interaction penalty. Units-carry accounts for about 59% of the 33.1pp no-carry-to-both-carries drop. That steelmans Haiku’s point: units are a major weakness, and a targeted loss could help. But the interaction and the 30.2pp gap from tens-only to both-carries make carry composition the more direct first target. I2 supplies explicit carry-trace supervision; I1 may sharpen digit decisions, but it does not directly supervise that composition step. The trace arm’s 1.10% under diluted single-position loss is a serious warning, not proof that full-trace supervision will fail.

On S2, full-trace supervision tests whether externalizing carry reduces the ±1 slips; I1 tests whether sharper digit-position supervision helps. On S3, the 14.7% s17 units result alongside 94.2% hundreds in that same seed supports Haiku’s wiring-failure interpretation—but it doesn’t prove I1 repairs it. The 92.2% hundreds figure is the a1 seed mean, so these are different statistics, not a contradiction.

**I2 test and falsifier:** Run five paired seeds at 38,400 matched draws per arm (192,000 training draws for I2). Pass requires both-carries exact ≥55% mean and at least 4/5 seeds beating paired baseline; preserve the other exact slice cells at ≥71.3% no-carry, ≥68.4% tens-only, and ≥51.8% units-only. Also require units overall ≥60%, with hundreds and tens not below their a1 seed means of 92.2% and 65.1%. Reject I2 if both-carries is <45% mean or answer accuracy given a correct trace is ≤20%; <20% end-to-end both-carries is a hard stop. If I2 fails, test I1 on matched seeds; require both-carries ≥55%, units overall ≥60%, and s17 units ≥40% from its 14.7% baseline, without the same slice-cell regressions.

**Cost:** I2 is 192,000 draws: about 4.4 runner-hours at 12.2 draws/s, or up to 8.7 hours at the stated 2× time cap. Rerunning a 192,000-draw matched baseline brings the total to 384,000 draws and about 8.7–13.1 hours; an already-matched baseline avoids that rerun. A fallback I1 arm adds 192,000 draws; its runner time depends on measured overhead.

**VERDICT:** I2 first, I1 second; ranking **has not moved**. Haiku’s audit lowers my forecast slightly: **FORECAST: 25%** chance I2 lifts both-carries from 38.2% to ≥55% at matched draws. **SATISFIED: NO**—the zero-draw check is useful, but not a valid stand-alone intervention gate, so the ranking disagreement remains. **Open question / data request:** On s17 and s53, what is both-carries units accuracy with carry tokens teacher-forced to gold, compared with ordinary predictions?
=== END ===
Close with VERDICT, FORECAST, SATISFIED-YES/NO + open question.