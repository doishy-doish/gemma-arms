ROLE: Engineer seat this round. Full world + rival R38 reply below; no other context exists. Search ON, cite URLs. Every claim cites a number below; numeric falsifier per claim; generic advice without number+mechanism invalid. Your doctrine: bank PROMOTE/HOLD/KILL per manifold item under standing laws (single-variable, falsifier-gated, matched draws = 76,800 per 4800 steps at bs16). Standing laws never bend for elegance.

WORLD CONDENSED — HALT-R 100,032-param char adder, vocab13 (no minus), binary a+b direct MSD answer unless stated. Full-parameter continued training from checkpoints. Mining: greedy pairs kept iff match program-computed gold sums (STaR verifier), fine-tune 50% mined + 50% random lengths<=W.
KEY NUMBERS: abacus vs control @2400 paired Δ+3.31pp median+2.54 4/7+ (t~0.94). Frozen W5: abacus@4800 79.9, control 0.000 all doses. W4bin decay: W6 16.4, W7 ~1.9, W9 ~0.2.
Hops (seeds31/53, mine30k+retention, 2400 steps): W5T 90.0/91.9 frozenW6 25.8/29.9 -> W6T 94.2/89.8 fW7 59.3/58.9 -> W7T 95.6/87.4 fW8 92.6/77.9 fW9 90.4/69.3 -> W8T 96.8/85.7 fW9 94.9/71.4 -> W9T 96.5/85.8. Skip-hops ctx48 seed31: mineW12 from hop7 bin yield78.6% -> W12T 91.4 fW13 83.3 fW14 71.7; mineW15 yield74.6% -> W15T 91.3 (ctx48 ceiling).
Ctx48 zero-training: hop7bin frozen W9/W10/W11/W12=92.0/89.8/89.4/75.5; un-hopped W4 bin 0.1/0/0/0.
Ternary trace (pad3, rev4 partials LSD, widths<=3): HR096 fresh normal s17: 1x3x2 72.0, 2x2x2 53.0, 3x3x3 2.0; s53 <=5.5. HR099 abacus-trace init-hop7bin: ternary <=17.5, 4term frozen 0, binary retention 86.5-94.5. HR099 fresh abacus-trace: ternary 0, binary <=11.5. Frozen ternary inference-only best 4.54% (727).
R38 FORECASTS: staged-composition-pass Luna18/Haiku8; joint-full-field Luna4/Haiku5; ctx96-W31 Luna35/Haiku5; subtraction Luna40/Haiku25.
HUB RESOLUTIONS SINCE R38 (executed):
R-1 Control means reconciled: 95.26 = seeds17/53 @4800; 91.00 = 5-seed @4800 mean. Both correct.
R-2 Pad4 retest hop9 bins (eval-only): s31 W4-tier 75.5%, s53 86.3% (W5 92.1/83.7, W6 95.4/86.1). Drift 10-20pp, no collapse.
R-3 Ctx48 mod32 ids: accuracy IDENTICAL (92.0/89.8/89.4/75.5). Analytic: ids>=32 occur only in post-answer pad positions, causally invisible to answer logits. S1 tail-artifact closed.
R-4 Overlap bound ~0.15 pairs worst cell, <0.1pp; hash audit remains M1.
MANIFOLD: M1 hash audit (0). M2 hop8 ctx48 W10 +2gap (0). M3 skip12 replicate seed53 (>=85% W12T pass). M4 random-only vs mined hop control (within5pp at W7frozen = mining adds nothing). M5 S5 2x2 pure-ternary @4800. M6 staged composition trace-copy->full ternary pure @9600 init hop7 x2seeds (pass ternary>=90 + frozen4term>=50). M7 ctx96 eval-only skip15 frozen W16-24 (W20>=50% pass). M8 subtraction vocab+1 @4800 >=90% trained widths<=3.
GOAL CANDIDATES: Luna: generalist=2seeds binary>=90+ternary>=90+frozen4term>=50; specialist=W31T>=90 in 2 hops from W15. Haiku: 1 checkpoint <=76,800 draws, 5 seeds worst>=85% binary+ternary+subtraction, frozen Wmax+1>=50%.

RIVAL R38 REPLY VERBATIM (Haiku):
## Forecast

- **P(staged composition reaches ternary â¥90% at widths â¤3 and frozen 4-term â¥50%): 8%.** Best ternary so far is 72.0% (1x3x2, HR096 s17), 4-term frozen is 0 in every run, and the two-field trace runs reached 0â17.5%.
- **P(joint from-scratch at 76,800 draws beats per-field specialists on both binary pad4 and ternary): 5%.** Joint binary reached 62â96% in HR096 but only 5.5â11.5% with the abacus trace, while specialists sit near 85â95%.
- **P(ctx96 shell plus skip-hop from the skip15 bin gives trained W31 â¥90% within 2 hops): 5%.** The skip15 bin is single-seed, and W31 requires a jump of 16 widths, far beyond the largest validated skip of 5.
- **P(subtraction via borrowed format reaches â¥90% trained widths â¤3 at 4800): 25%.** Adding '-' is required only if outputs can be negative, and a new symbol means new embedding and output rows, so the format is not truly borrowed.

## Suspicion audit

FOLLOW means the suspicion holds and needs a test. STRAYS means the evidence does not support it.

| ID | Verdict | Numeric reason | Cheapest falsifier |
|---|---|---|---|
| S1 | **STRAYS** | If significance ids track place count, W9âW12 use ids near width plus a few, well below 32, so the 32â47 table tail is mostly unused. Control's exact-zero W5 shows the table is not what carries transfer. | Zero-training: rerun the hop7 bin at W10 with ids remapped mod 32. A drop below 10% would mean an artifact. |
| S2 | **FOLLOW** | The verifier is exact gold, so mining is rejection-sampling distillation. The model contributes greedy generation at width W. Frozen W+1 yield is 25.8% at hop4â5, so part of the filter's output already exists before fine-tuning. | Fine-tune on unfiltered random pairs with lengths â¤W+1 at 76,800 draws. If that lands within 5pp of mined at W+1, mining adds nothing. |
| S3 | **FOLLOW** | Skip-hop claims of 91.4 and 91.3 come from one seed against Â±4â5pp rerun noise. Retention draws at W1â3 can hit eval cells. The abacus-vs-control gain (+3.31pp, Îsd 9.29, n=7) gives tâ0.9. | Count retention/eval overlap. Run two more skip-hop seeds; the claim survives only if both reach â¥85%. |
| S4 | **FOLLOW** | No pad4 binary test on the hop9 bin is recorded. The 86.5â94.5 retention figure came from the hop7 bin. | Inference-only pad4 eval on the hop9 bin, W1â4, n=200 each. Below 85% indicates format lock. |
| S5 | **FOLLOW** | Seed alone moved ternary from 72.0% (s17) to â¤5.5% (s53) on identical HR096 config, a larger effect than any dose or format change measured. HR099 C1 kept binary at 86.5â94.5 while ternary fell to 0â17.5, so dose alone does not explain ternary failure. | One ternary-only abacus-trace run at 76,800 draws on two seeds. Both â¥50% means dose and MSD/LSD interference are not dominant. Both â¤10% means the trace format dominates. |
| S6 | **FOLLOW** | Both fork branches failed at the measured dose. (a) joint binary reached 5.5â11.5% under the trace; (b) ternary reached 0â17.5%. The fork does not resolve the seed problem. | See the terminal goal below. |

## Most surprising anomaly

**A1 (frozen +1 and +2 gaps closing with hops)** is the most surprising. The +1 leap rises 28â59â85% and the +2 leap rises 6â36â80%, so the gap narrows with hops rather than staying fixed. My best mechanism is that repeated training on long carry chains teaches a width-general per-place rule, and that rule is what improves at unseen widths. Self-falsifier: if the +1 minus +2 gap at hop8 is not below 10pp on the same seeds, the closure is a seed-selection artifact. A separate check is to train on uniform lengths â¤W+1 with no mined pairs; if that matches the mined bin at W+2, the mining is not the cause.

## Data request

Two zero-training slices can be computed from existing bins:
1. Hop9 bin, pad4 binary, W1â4, n=200 per width, fixed rng. Under 85% at any width confirms S4 (format lock). Passing means format is not the bottleneck.
2. Hop7 bin at ctx48, W10, with significance ids remapped mod 32. A drop below 10% confirms S1 as an artifact. No drop clears S1.
3. Overlap count between retention draws at W1â3 and the eval cells. Any overlap above zero means the measured W1â3 numbers need re-scoring on a deduplicated set (S3).

## Improvements manifold (cheapest first)

1. **Reconcile the control numbers (0 draws).** Table 1 gives control@4800 as seeds 17/53 = 95.51/95.01 (mean 95.26), but the abacus comparison uses control mean 91.00, worst 86.99. Falsifier: any mismatch above 3pp means the comparison is invalid.
2. **Hop9 pad4 and ctx48 mod-32 evals (0 draws).** Falsifiers as above (85% and 10% thresholds).
3. **Dedupe retention against eval cells (0 draws).** Falsifier: any overlap at W1â3 forces re-scoring.
4. **Ternary-only abacus trace, 2 seeds (76,800 draws per seed).** Falsifier: â¥50% both seeds clears trace; â¤10% both implicates trace format.
5. **Skip-hop replication at W12 direct from hop7 bin, seeds 17 and 53 (76,800 each).** Falsifier: below 85% on either seed kills the skip-hop claim.
6. **Random-length-only control vs mined, matched budget (76,800).** Falsifier: within 5pp at W+2 means mining adds nothing (S2).

Each of these fits the 76,800-draw budget per run, and items 1â3 cost nothing.

## Satisfied

**SATISFIED-NO.** Open questions:
- Which control number is correct, 95.26 or 91.00?
- Does the hop9 bin pass pad4 binary?
- Do retention draws collide with eval cells at W1â3?
- Does skip15 replicate beyond seed 31?
- Does the trace format or seed dominate ternary failure (S5)?

**Terminal goal (falsifiable):** one checkpoint trained at â¤76,800 draws, five seeds, with the worst seed reaching â¥85% exact on widths â¤3 for binary pad4, ternary 1x3x2 and 2x2x2, and subtraction if added. Frozen W(max+1) must be â¥50%.

**Sources:** parametric-only. No web search was run, since the world as described is closed and contains no external context.

TASK (<1100 words, forecast+satisfied survive truncation):
1) FORECAST FIRST: P(M6 staged composition passes its terminal thresholds), P(M7 zero-training W20 frozen >=50%), P(M3 seed53 skip12 replicates >=85%), P(M8 subtraction >=90% trained). One line each.
2) STEELMAN the rival's most-disagreed R38 forecast (ctx96 35v5 or subtraction 40v25): strongest form + what evidence would move you to their number.
3) KILL one manifold item M1-M8 with a one-run falsifier (name item, threshold, cost in draws). Others: PROMOTE/HOLD/KILL bank verdicts in one line each.
4) IMPROVE: 2 merged improvements to surviving items (falsifier + cost + delta).
5) Goal vote: which terminal-goal formulation (Luna/Haiku/own) is falsifiable and sufficient, amend if needed.
6) SATISFIED-YES (zero open questions) or SATISFIED-NO + exact remaining questions. Sources or parametric-only.