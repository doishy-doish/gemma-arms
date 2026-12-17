ROLE: Forecaster seat this round. Full world + rival R38 reply below; no other context exists. Search ON, cite URLs. Every claim cites a number below; numeric falsifier per claim; generic advice without number+mechanism invalid. Your doctrine: predicted outcome BANDS for the top manifold items, P(terminal goal certified under the voted formulation), and the single delta that changes the forecast most. Reasoning (>=2 sentences) before every number.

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

RIVAL R38 REPLY VERBATIM (Luna):
**Forecasts** *(subjective probabilities; each criterion is the stated numeric falsifier)*  
P(staged composition reaches ternary â¥90% at widths â¤3 **and** frozen 4-term â¥50%): **18%**; falsified by either metric missing its threshold after the specified run.  
P(joint full-field training from scratch at 76,800 draws beats per-field specialists on both binary pad4 and ternary): **4%**; falsified if it fails to exceed either specialistâs score.  
P(ctx96 shell + skip-hop from skip15 reaches trained W31 â¥90% within 2 hops): **35%**; falsified by W31 <90% after hop 2.  
P(borrowed-format subtraction specialist reaches trained widths â¤3 â¥90% at 4,800 steps, with âââ added): **40%**; falsified by any trained width scoring <90%.

**Suspicion audit** *(verdict is about whether the concern follows from this record; falsifiers are proposed tests)*

- **S1 â FOLLOW:** The shell results are strongâhop7 gives W9âW12 = 92.0/89.8/89.4/75.5âbut ids 32â47 were never trained, and there is no tail/pad-id control. The numbers support transfer, not its mechanism. **Cheapest falsifier:** zero-training prompt variants at W9âW12; if shifting/padding the tail changes accuracy by <5 percentage points, a tail-id artifact becomes less likely.
- **S2 â FOLLOW:** Mining uses gold sums as a verifier; yields of 25.0â96.1% show the model supplies candidate pairs, not correctness labels. Calling this wholly self-taught overstates the evidence. **Falsifier:** on a held-out pool, report both candidate yield and the fraction of verifier-approved pairs independently confirmed; any incorrect approved pair falsifies verifier integrity.
- **S3 â FOLLOW:** Hop eval cells use rng 515000+ and differ from frozen cells, but retention collisions are unresolved; skip-hops have one seed, while rerun noise is Â±4â5pp. **Cheapest falsifier:** hash all eval pairs against every mining/retention set; zero overlaps falsifies the collision concern. Replicate skip-hops on seed53; a â¥10pp drop from seed31 would falsify robustness.
- **S4 â FOLLOW:** There is no stated post-hop9 pad4 retest. HR099 C1âs 86.5â94.5% binary retention is from a hop7 bin after ternary training, not hop9. **Cheapest falsifier:** evaluate existing hop9 bins on 3,850 pad4 cells per seed; â¥90% on both seeds and within 5pp of their pre-hop9 scores falsifies meaningful format forgetting.
- **S5 â FOLLOW:** The cause is unidentified: HR099 C2 abacus-trace scores 5.5â11.5% binary, while HR096 s17 normal-position joint training reaches 62.5â96% binary pad4 and some ternary cells reach 72%. **Discriminating test:** matched-seed, matched-dose 2Ã2 ablation of trace format (normal/abacus) and initialization (fresh/hop bin); a â¥20pp format effect with <5pp seed effect would implicate format, not unlucky seed. Cost: 4 arms Ã 2,400 steps = 153,600 draws.
- **S6 â FOLLOW:** The fork is incomplete: HR099 weakens route (b), but does not test staged composition or subtraction. **Operational criteria:** âgeneralistâ = two seeds each achieve binary pad4 â¥90%, ternary widths â¤3 â¥90%, and frozen 4-term â¥50%; âspecialist procedureâ = two seeds reach trained W31 â¥90% within two hops from W15. The terminal hop-chain goal is the latter; neither is certified by current results.

**Most surprising: A1.** Frozen +2 transfer rises from about 6% (hop5âW7) to about 36% (hop6âW8) to about 80% (hop7âW9), while frozen +1 is about 28%, 59%, 85%, then 83%. A plausible mechanism is that successive verified-width training builds a more reusable carry routine, so later training improves extrapolation rather than merely fitting the next width. But hop, yield, and seed change together, so this is not causal evidence. **Self-falsifier:** matched seeds and equal 2,400-step doses; if hop-W+1 training fails to beat hop-W training on W+2 by â¥10pp in both seeds, the proposed mechanism lacks support.

**Data request â zero training:** Score existing hop9 bins on the original pad4 format, using 3,850 cells per seed and report exact-match plus per-width scores. If both seeds score â¥90% and remain within 5pp of their pre-hop9 pad4 scores, format-locking is weakened; if either falls by >10pp, it is supported. This also addresses S4 without spending training draws.

**Improvements manifold** *(ranked by cost; 76,800 draws = 4,800 steps)*

1. **Eval/retention hash audit:** 0 training draws. Falsifier: any eval collision; zero collisions clears this specific leakage risk.
2. **Hop9 pad4 retest above:** 0 training draws. Falsifier for preservation: either seed <90% or >10pp below baseline.
3. **Ctx48 tail/pad perturbation:** 0 training draws; â¥2,000 prompts per width W9âW12. Falsifier for robustness: any shift causes >10pp loss.
4. **Matched A1 dose test:** 2,400 steps per arm (38,400 draws); two arms cost 76,800 draws per seed pair. Falsifier: hop-W+1 does not improve W+2 by â¥10pp in both seeds.
5. **Trace-format ablation for S5:** 4 Ã 2,400 steps = 153,600 draws. Falsifier for format dominance: normal vs abacus differs by <5pp while seed/initialization explains â¥20pp.
6. **Staged composition run:** trace-copy stage, then full ternary from a hop-bin initialization, with 9,600 pure-ternary steps (153,600 draws) at the final stage. Falsifier: either ternary widths â¤3 <90% or frozen 4-term <50% on either of two seeds.
7. **Subtraction pilot:** add âââ; 4,800 steps = 76,800 draws, two seeds. Falsifier: any trained width â¤3 <90%; success would still require checking unseen-width transfer.

**SATISFIED-NO.** Open questions: whether shell transfer survives tail/pad perturbations; whether eval and retention overlap; whether hop9 preserves pad4; which S5 factor dominates; whether A1 is causal or seed/dose confounding; and whether either proposed terminal goal is reached on two seeds.

**Sources:** parametric-only.

TASK (<1100 words, forecast+satisfied survive truncation):
1) FORECAST FIRST: P(M6 staged composition passes its terminal thresholds), P(M7 zero-training W20 frozen >=50%), P(M3 seed53 skip12 replicates >=85%), P(M8 subtraction >=90% trained). One line each.
2) STEELMAN the rival's most-disagreed R38 forecast (ctx96 35v5 or subtraction 40v25): strongest form + what evidence would move you to their number.
3) KILL one manifold item M1-M8 with a one-run falsifier (name item, threshold, cost in draws). Others: PROMOTE/HOLD/KILL bank verdicts in one line each.
4) IMPROVE: 2 merged improvements to surviving items (falsifier + cost + delta).
5) Goal vote: which terminal-goal formulation (Luna/Haiku/own) is falsifiable and sufficient, amend if needed.
6) SATISFIED-YES (zero open questions) or SATISFIED-NO + exact remaining questions. Sources or parametric-only.