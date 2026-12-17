RECAP (same world as R1): champion i1 silent+units-wt x3, 5-seed both-carries 60.3%, overall 55.0% @38,400 draws. HR-087: MEMgap +50..+62pp, SYM 19.0-34.4%, TOGGLE 26.2->53.8, PATCH b1 26.3->55.3 / b0 4.0-16.7 washed out, GEN~0; i2 trace faithful P(ans|trace wrong)=0.0%, trace-gen 57%. HR-086: parent carry probe 79.8/84.2% vs units-digit readout 14.8%. TRM arXiv 2510.04871: y/z latents, 16 sup steps x n=6 updates, deep supervision, detached z, Sudoku 5M 87.4% depth42, 1K puzzles x1000 shuffles. User premise: true sequential thinking improves units->tens->hundreds in order; ours does not.
ORCHESTRATOR TAKE (named participant, recompute/attack freely):
O1 STORED-ORIENTATION BIAS: our trainer draws indices into 3,850 unordered pairs and renders pairs[idx] AS STORED (hr084-torch-train.py:165) — swapped orientation is NEVER trained. SYM 19-34% is therefore partly a training artifact, not pure model property. B-arm oriented sampling directly removes this.
O2 FINITE SPACE: pad-2 operands = 10,000 ordered pairs total; stream 3,850 unordered excludes 1,200 primary clusters (2,382 oriented). "Infinite stream" at L2 = uniform oriented pool; TRM's 1000x shuffle multiplier has no addition analogue beyond swap x2 unless operand range expands. Haiku is right A-augmentation collapses to B's.
O3 MEMgap REDEFINITION PROPOSAL (answers Haiku Q1): B-pool = 10,000 ordered minus primary oriented (2,382) minus a FROZEN unseen-test set of 1,000 oriented pairs (seeded, disjoint, banked before training) = 6,618 pool. Sampler logs per-pair exposure counts + distinct-pair count per run. Seen := exposure>=1 (expect ~99% of pool at 38,400 draws); unseen := the frozen 1,000 (sum/range-matched to pool). MEMgap = seen-exact minus frozen-unseen-exact. This keeps MEMgap meaningful and novelty identical across arms.
O4 CKPT PATCH BUILT (not fired): trainer now has --ordered-pool and --ckpt-eval steps (per-digit primary curve in receipt ckptCurve), Pyodide COMPILE-OK. Existing champion runs have NO checkpoint curves (endpoint bins only) — Haiku Q4 answer: curves do not exist retroactively; B run will produce them. Adopting Haiku refinement: onset ordering alone insufficient (parallel carry-lookahead is legitimately simultaneous); discriminator = conditional gap P(tens|units correct)-P(tens|units wrong) >=30pp early = sequential cascade.
O5 D-ARM: Luna abstained D; Haiku ranks D (B + swap-consistency KL, ~2x cost) 2nd with highest P=0.18. Open: B-then-D sequence vs combined first?
O6 A5 CONTROL: Haiku self-falsifier accepted as design — random label function of (a_units,b_units) probe >=75% voids carry claim. Cheap; queue with next probe run.

RIVAL VERBATIM — LUNA R1:
1) **RANKING A/B/C/D**

**B > A > C > D. Run B first:** keep the champion’s silent i1 architecture and loss, change only sampling to fresh operand examples with both orientations represented. That isolates whether finite-stream recurrence explains the **+50 to +62 pp MEMgap** and **19.0–34.4% SYM**, without A’s **7–42×** per-draw compute multiplier (HR-087; world data).

**A:** next, test whether a shared latent loop improves algorithmic generalization beyond B; the TRM paper motivates recurrence but does not establish that it transfers to addition. <citation src="1"></citation>

**C:** third; faithful i2 traces have a clear generation bottleneck (**57% traceExact; 0.0% answer-correct given wrong trace**), but current evidence does not show that improving trace generation will fix symmetry or generalization (HR-087; world data).

**D:** abstain—B is the cleanest first causal test; adding another mechanism now would confound the sampling-versus-architecture comparison.

**Fairness:** use **38,400 training draws** as the primary data-efficiency unit, reporting FLOPs and wall-time separately. For a compute-matched A comparison, compare against roughly **5,486 to 914 B draws** (38,400÷7 to 38,400÷42); do not call equal draws compute-fair (world budget and A cost).

2) **Most-surprising anomaly + mechanism + self-falsifier**

A1: **+50 to +62 pp MEMgap** after **38,400 draws** over **3,850 pairs** (about **10 draws/pair**) is striking. My working mechanism is that repeated examples let the model memorize input-output associations while weakly learning a rule; that fits the large gap and low **19.0–34.4%** symmetry, but does not prove recurrence is unnecessary (HR-087; world data). **Falsifier:** if B, with no repeated operands and the same **38,400 draws**, reaches **MEMgap <10 pp**, that supports recurrence/repetition as a major cause; if its gap remains **≥30 pp**, finite-stream repetition alone is not sufficient.

3) **Falsifier table**

Use these pre-registered cutoffs for each arm; middle values are inconclusive. “PATCH” is block0/block1 donor-carry flip accuracy; “GEN” is exact accuracy on the predefined longer-length split.

| Arm | MEMgap pass / fail | SYM pass / fail | TOGGLE pass / fail | PATCH pass / fail | GEN pass / fail |
|---|---|---|---|---|---|
| **A** | <10 / ≥30 pp | >90 / ≤50% | ≥80 / ≤55% | block0 ≤20% and block1 ≥75% / block1 ≤55% or block0 ≥50% | ≥50 / ≤10% |
| **B** | <10 / ≥30 pp | >90 / ≤50% | ≥80 / ≤55% | block0 ≤20% and block1 ≥75% / block1 ≤55% or block0 ≥50% | ≥50 / ≤10% |
| **C** | <10 / ≥30 pp | >90 / ≤50% | ≥80 / ≤55% | block0 ≤20% and block1 ≥75% / block1 ≤55% or block0 ≥50% | ≥50 / ≤10% |

These thresholds test against current anchors: MEMgap **+50 to +62 pp**, SYM **19.0–34.4%**, TOGGLE **53.8%** best, PATCH block1 **53.7–55.3%** versus block0 **4.0–16.7%**, and GEN about **0%** (HR-087; world data). **Overall pass** requires all five pass thresholds, plus both-carries **≥55%**.

4) **Sequential-acquisition test**

On the same held-out items, report units-, tens-, and hundreds-digit accuracy at checkpoints **0, 100, 300, 600, 1,200, and 2,400 steps**, stratified by carry requirements and matched for item difficulty. A sequential signature would be units improving first, then tens, then hundreds: require each digit’s first **≥10 pp** gain to occur at a later checkpoint than the preceding digit, with a **≥10 pp** lead at at least **2 adjacent checkpoints**. If all three first improve in the same checkpoint or stay within **±5 pp**, that falsifies this operational signature and supports simultaneous acquisition instead. Digit-readout accuracy already rises together from **78.8–82.2% at 2,400** to **92.8–95.6% at 4,800**, which motivates checking checkpoint-level ordering rather than inferring it from final scores (HR-086; world data).

5) **DATA REQUEST**

Compute the **1,200 held-out examples × 5 seeds × 6 checkpoints** slice above, retaining per-example digit correctness, carry pattern, operand-swap mate, exact-match status, and training-example exposure count. Report paired deltas and confidence intervals. If units lead tens and hundreds by the stated **10 pp / two-checkpoint** rule, raise A; if B drives MEMgap below **10 pp** and SYM above **90%**, keep B first and deprioritize A; if digit gains are simultaneous and B misses either threshold, move A ahead of C. Also report TOGGLE and block0/block1 PATCH on those same checkpoints against the table’s cutoffs.

6) **FORECAST**

Subjective probability of achieving **all three** requested targets—MEMgap **<10 pp**, SYM **>90%**, and both-carries **≥55%**—at **38,400 draws**: **A: 8%; B: 4%; C: 1%**. The low estimates reflect that the best observed both-carries result is **60.3%**, but current SYM is at most **34.4%** and the measured MEMgap is at least **50 pp** (HR-087; world data). A is slightly favored over B because recurrence could help rule-like generalization, but that transfer is unverified; the TRM result is on a different task. <citation src="1"></citation>

7) **SATISFIED-YES** — zero open questions.

**Sources**
- Jolicoeur-Martineau, *Less is More: Recursive Reasoning with Tiny Networks* (2025): https://arxiv.org/abs/2510.04871 <citation src="1"></citation>
- HALT-R results and thresholds above: **parametric-only** (docs HR-085 through HR-087 and doc56, as provided).
ROUND 2 TASK (steelman ONE rival claim, KILL one with numeric falsifier, then):
1) RANKING update A/B/C/D after rival + O1-O6. Specific: B-pool redefinition O3 acceptable? B-then-D or B+D first? A FLOP-matched design worth queueing (state Nsup/n/cost multiplier you would actually run)?
2) SEQUENTIAL TEST final form (merge Luna onset rule + Haiku conditional gap; state pass/fail thresholds).
3) FORECAST P(MEMgap<10 AND SYM>90 AND both-carries>=55) per arm, updated.
4) DATA REQUEST (exact slice + what each outcome changes).
5) SATISFIED-YES zero-open or SATISFIED-NO + exact open questions. <1100 words. Every claim cites a number above or in rival text. End: Sources list or parametric-only.
