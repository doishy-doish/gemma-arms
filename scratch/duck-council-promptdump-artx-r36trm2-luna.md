RECAP (same world as R1): champion i1 silent+units-wt x3, 5-seed both-carries 60.3%, overall 55.0% @38,400 draws. HR-087: MEMgap +50..+62pp, SYM 19.0-34.4%, TOGGLE 26.2->53.8, PATCH b1 26.3->55.3 / b0 4.0-16.7 washed out, GEN~0; i2 trace faithful P(ans|trace wrong)=0.0%, trace-gen 57%. HR-086: parent carry probe 79.8/84.2% vs units-digit readout 14.8%. TRM arXiv 2510.04871: y/z latents, 16 sup steps x n=6 updates, deep supervision, detached z, Sudoku 5M 87.4% depth42, 1K puzzles x1000 shuffles. User premise: true sequential thinking improves units->tens->hundreds in order; ours does not.
ORCHESTRATOR TAKE (named participant, recompute/attack freely):
O1 STORED-ORIENTATION BIAS: our trainer draws indices into 3,850 unordered pairs and renders pairs[idx] AS STORED (hr084-torch-train.py:165) — swapped orientation is NEVER trained. SYM 19-34% is therefore partly a training artifact, not pure model property. B-arm oriented sampling directly removes this.
O2 FINITE SPACE: pad-2 operands = 10,000 ordered pairs total; stream 3,850 unordered excludes 1,200 primary clusters (2,382 oriented). "Infinite stream" at L2 = uniform oriented pool; TRM's 1000x shuffle multiplier has no addition analogue beyond swap x2 unless operand range expands. Haiku is right A-augmentation collapses to B's.
O3 MEMgap REDEFINITION PROPOSAL (answers Haiku Q1): B-pool = 10,000 ordered minus primary oriented (2,382) minus a FROZEN unseen-test set of 1,000 oriented pairs (seeded, disjoint, banked before training) = 6,618 pool. Sampler logs per-pair exposure counts + distinct-pair count per run. Seen := exposure>=1 (expect ~99% of pool at 38,400 draws); unseen := the frozen 1,000 (sum/range-matched to pool). MEMgap = seen-exact minus frozen-unseen-exact. This keeps MEMgap meaningful and novelty identical across arms.
O4 CKPT PATCH BUILT (not fired): trainer now has --ordered-pool and --ckpt-eval steps (per-digit primary curve in receipt ckptCurve), Pyodide COMPILE-OK. Existing champion runs have NO checkpoint curves (endpoint bins only) — Haiku Q4 answer: curves do not exist retroactively; B run will produce them. Adopting Haiku refinement: onset ordering alone insufficient (parallel carry-lookahead is legitimately simultaneous); discriminator = conditional gap P(tens|units correct)-P(tens|units wrong) >=30pp early = sequential cascade.
O5 D-ARM: Luna abstained D; Haiku ranks D (B + swap-consistency KL, ~2x cost) 2nd with highest P=0.18. Open: B-then-D sequence vs combined first?
O6 A5 CONTROL: Haiku self-falsifier accepted as design — random label function of (a_units,b_units) probe >=75% voids carry claim. Cheap; queue with next probe run.

RIVAL VERBATIM — HAIKU R1:
## 1) Ranking: run B first

**Run B first, because its result decides what to run next.** B changes only the sampling, so it tests whether repetition (A1) causes the memorization gap. D ranks second and is the likely follow-up: it adds a swap-consistency term to B. A ranks third because its compute advantage is unproven at matched FLOPs. C ranks last because it does not touch MEMgap or SYM.

| Rank | Arm | Mechanism | Cost per draw | Fairness note |
|---|---|---|---|---|
| 1 | B | Champion loss and weights, with fresh operand pairs and random orientation each draw. Isolates repetition as a cause. | 1x champion | Draws and FLOPs match, since per-draw cost is identical. |
| 2 | D | B plus swap-consistency loss: L = CE(p(a,b)) + λ·KL(p(a,b) ‖ p(b,a)). Attacks SYM directly. | About 2x (two forwards per draw) | Compare at matched draws and report FLOPs. |
| 3 | A | TRM-style y/z loop: 16 supervision steps of 6 latent updates plus 1 answer update. Nominal forward cost is about 112 passes per draw, reduced by detaching z. | Your stated 7–42x | Match FLOPs, not draws. At 7x, A gets about 5,500 draws; at 42x, about 900. |
| 4 | C | Keeps the faithful trace and adds per-token supervision or trace weighting. | Estimated 1.3x | Matched draws. |

Two points about A. First, TRM's infinite-augmentation advantage comes from rule-preserving shuffles of Sudoku grids. For addition, the only label-preserving augmentations are swap and fresh pairs, so A's data advantage reduces to B's. Second, B has a validity problem. 38,400 draws with no repeated pairs is impossible within the 3,850-pair pool, so B must sample from a larger space, which changes the number of distinct pairs and confounds novelty with repetition. The variable to report is the count of distinct pairs seen per run. MEMgap is also undefined under B unless the 1,200 held-out clusters are excluded from the training sampler and "seen" is redefined.

## 2) Most surprising anomaly: A5

**The parent's carry is decodable at 80–84% at step 0, yet its units-digit readout is near chance (14.8% against a 10% baseline).** My mechanism is that carry probes can read operand features rather than computed carries. The predicate "a_units + b_units ≥ 10" is close to a function of the two input embeddings, so a linear probe can find it without any addition circuit being used. The readout failing while the probe succeeds would then mean the probe is reading inputs, not a computed carry.

**Self-falsifier:** train the same probe on a control target built from the same operand digits but not carry, such as a random label function of (a_units, b_units). If the control scores at least 75%, A5 is void and the carry claim falls. If the control stays at or below 55% while the carry probe stays at 80% or higher, the representation is real but the readout does not use it, which points to a wiring problem rather than missing computation.

## 3) Falsifier table per arm

Thresholds are my proposals, not thresholds from the world. The champion column shows current values from doc55 and doc54.

| Metric | Pass | Fail | Champion now | Notes |
|---|---|---|---|---|
| MEMgap | <10pp | ≥20pp | +50 to +62 | Invalid under B unless the eval split is fixed and "seen" is redefined. |
| SYM | >90% | <60% | 19–34% | D should move this most. |
| Both-carries | ≥55% | <50% | 60.3% | Must not regress when fixing MEMgap or SYM. |
| TOGGLE | ≥80% | <50% | 53.8% | Tests tens digit following units-carry. |
| PATCH block1 | ≥70% | <40% | 53.7–55.3% | Late-layer causality should persist. |
| PATCH block0 | ≤20% | ≥50% | 4–17% | Passing supports A3 (late-only causality). |
| PERTURB +1 | ≥90% | <70% | 75.8–84.0% | Consistency under a +1 perturbation. |
| GEN length | informational | informational | ~0% | Gating at 20% would fail every arm at this budget, so I do not gate on it. |

## 4) Sequential-acquisition test

The world has no per-digit curves across checkpoints, only endpoints, so this test cannot yet be run. Here is the design. Evaluate per-digit exact accuracy every 200 steps on the fixed held-out set. Define onset(k) as the first checkpoint where digit k reaches 50% of its final accuracy. Measure P(tens correct | units correct) minus P(tens correct | units wrong), and the same for hundreds given tens.

- **Sequential signature:** onset(units) < onset(tens) < onset(hundreds), each separated by at least one checkpoint. The conditional gap is at least 30pp in early checkpoints, because errors cascade upward from low digits.
- **Simultaneous memorization:** all onsets fall within one checkpoint. The conditional gap stays within ±10pp at every checkpoint, so tens errors are uncorrelated with units errors.

A caveat on the premise: a parallel carry-lookahead circuit can be correct without any ordering. The absence of ordering therefore does not prove memorization. The conditional gap is the discriminator, not the ordering alone. HR-085's middle-digit collapse under uniform training fits the simultaneous pattern, but it is not decisive without the curves.

## 5) Data request

Compute per-digit exact accuracy at 200-step intervals on the 1,200 held-out clusters for the runs a1-s53-2400, a1-4800, and i1-4800 (doc55). Also report the conditional accuracies from section 4, the count of distinct training pairs per run, and the exact seen/unseen split definition. Outcomes:

- **B gives MEMgap <10 and SYM >90:** repetition is the main cause of A1. A then only needs to beat B on both-carries, which is a much lower bar.
- **B keeps MEMgap ≥30:** repetition is not the cause. Architecture or evaluation shift is, and A moves up.
- **Per-digit curves show ordered onsets with a conditional gap ≥30pp:** A6 moves toward sequential acquisition, and C's trace work gains priority.
- **Carry-probe control scores ≥75%:** drop the A5 claim.

## 6) Forecast

P(MEMgap <10 AND SYM >90 AND both-carries ≥55) by arm:

- **B: 0.15.** Repetition removal is plausible, but SYM above 90% needs near-perfect orientation invariance that B does not directly train.
- **D: 0.18.** Its swap-consistency term targets SYM, but it is confounded with B's loss change if run first.
- **A: 0.08.** Recurrence is unlikely to fix SYM on its own, and FLOP-matched it has fewer draws.
- **C: 0.03.** It leaves MEMgap and SYM untouched.

These are priors, conditional on the MEMgap definition being valid under B.

## 7) Satisfied?

**SATISFIED-NO.** Open questions:

1. How is "seen" defined under an infinite sampler, and does MEMgap remain meaningful?
2. Does the carry probe survive a selectivity control (section 2)?
3. Does A's advantage hold at FLOP-matched budget?
4. Do per-digit, per-checkpoint curves exist for the champion runs?

**Sources:** Parametric only; I ran no search, since the world text is self-contained. The TRM reference is https://arxiv.org/abs/2510.04871 (Tiny Recursive Model, arXiv, 2025). I took it from the world text and did not re-verify it.
ROUND 2 TASK (steelman ONE rival claim, KILL one with numeric falsifier, then):
1) RANKING update A/B/C/D after rival + O1-O6. Specific: B-pool redefinition O3 acceptable? B-then-D or B+D first? A FLOP-matched design worth queueing (state Nsup/n/cost multiplier you would actually run)?
2) SEQUENTIAL TEST final form (merge Luna onset rule + Haiku conditional gap; state pass/fail thresholds).
3) FORECAST P(MEMgap<10 AND SYM>90 AND both-carries>=55) per arm, updated.
4) DATA REQUEST (exact slice + what each outcome changes).
5) SATISFIED-YES zero-open or SATISFIED-NO + exact open questions. <1100 words. Every claim cites a number above or in rival text. End: Sources list or parametric-only.
