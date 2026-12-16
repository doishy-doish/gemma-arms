# Council R31 — Haiku seat: a3 B1 failed to ignite under our trainer; why, and what is the decisive next arm?

You are the Haiku seat of an external council for a tiny-LM arithmetic research loop. Receipt-clean seats only: every number below is from banked receipts or verified repo files; check claims against them, do not invent numbers. Oss seat excluded (documented fabrications). Goal is CONSTRUCTIVE: attribute the a3 failure correctly and pick the single decisive next arm (one variable at a time). Emphasis for this seat: estimators, matched budgets, falsifiable thresholds — attach a number or kill-condition to each claim.

## Frozen setup (HR-083, doc25+26+30; parent SHA 8edc86a2…30b9c, 100,032 params, vocab13, RoPE, ctx32)
TF.js CPU trainer, Adam lr.001, batch16, **single sampled target position per row** (16 supervised targets/step), 2400 steps = 38,400 draws/cell, 5 seeds. Stream range-complete 00–99 excl primary (3,850 pairs). Arms: a1 silent pad3 MSD direct / a2 +cellbalanced sampler / a3 +B1 carry-token scratchpad (digit,carry)×2 LSD + `=` + varlen answer. Primary: pair-disjoint max-operand≥50, 1,200 clusters/4,764 oriented. HR-081 baseline (600 steps, old stream): 0/4,764 all arms.

## HR-083 results so far (receipts; GH full-stream evals + gated verdict pending at writing)
- a1 silent-direct primary exact @2400 (all seeds): s17 9.0%, s31 29.0%, s47 19.9%, s53 58.1%, s67 48.6% (mean ≈33.3%).
- a2 +cellbalanced: s17 24.0%, s31 24.6%, s47 21.0%, s53 22.7%, s67 68.1% (mean ≈32.1%) — sampler ≈ neutral pooled; huge seed variance (a2·s67 late cliff: 4.3% @1200 → 68.1% @2400).
- **a3 B1 scratchpad complete (all seeds): s17 56/4764=1.18%, s31 92=1.93%, s47 52=1.09%, s53 40=0.84%, s67 22=0.46%; pooled 262/23820 = 1.10%.** traceAcc s31/s17 = 3.02% both; checkpoints @600/@1200 = 0% (s31/s17); invalid s31 1.68%, s17 0.13%; units 21–25%. Raw a3 outputs: trace-shaped strings collapsing to degenerate attractors (e.g. `0101=100`), trace present but wrong. Pooled a1 = 7842/23820 = 32.92%, a2 = 7644/23820 = 32.09% (Δa2−a1 = −0.83pp).
- Contrast: a1 checkpoint curve rises steeply 1200→2400 (≈4–8% @1200 → 21–58% @2400 on seen cells).

Closures (banked): partition is unordered — 5050 pairs (100×101/2 incl. diagonals) = 1200 primary + 3850 stream; oriented primary = 4764 (diagonals excluded). HR-081 config: 600 steps, 9,600 targets/seed, arms unstratified/stratified(8HL/8HR)/LSD-reversed, 2282-pair manifest stream, seeds 17/31/47. 'Units ≥60%' milestone = pooled primary units-digit accuracy ≥60% (M1/M2 per-digit gates remain doc26 text). R30-STACK Haiku proposed: fresh-init a1 control first (current stack), PyTorch parity bar logits ≤1e-4 + 100% argmax + grad ≤1e-3, STaR ignition round-0 ≥5% — adjudicate these in Q2/Q3.

## External contrasts (verified, doc30)
- starlab (GitHub, **103,055 params**, PyTorch CPU from scratch): **identical B1 format** `o0 c1 o1 c2 o2`, STaR loop → 58.2% (matched control 10.5%); seeds bistable 13.6/70.1/90.9%. Full-sequence training (not single-position), self-generated verified traces accumulate ≤863 chains over 6 rounds, gold seed only 240.
- ChainOfThought-Arithmetic (GitHub, **body 100,736**, PyTorch from scratch): 3-digit scratchpad formats 100% @10k problems×50ep bs256 answer-token loss (=500k row-draws); direct 8.33%; k1 needs ~2k problems.
- tiny-math (805,632, PyTorch): CoT 100% @1.78M problems, cliff between 357k→1.78M problems.
- Protoreasoning (~1M, Dyck): trace ≻ vanilla; filler-dot ablation proves content matters.
- TokenMix: cold-start at larger width = 0.00% vs warm-curriculum 99.25% (init/curriculum load-bearing).

## Engine-breakdown framing (user-directed, this round)
Think of the stack as an engine. PROPULSION (light) = trainer framework, loss masking, batch, optimizer/schedule. FUEL = init (parent/fresh), data stream coverage and dose, gold vs self-mined data. BODY = architecture shape/size, positional scheme, context. ENGINE TYPE (deepest) = cognition mechanism: silent direct vs visible B1 trace vs m-ladder split vs latent recurrence vs filler/pause tokens vs STaR self-training loop vs separator-slot silent compute. METALS = tokenizer/rendering: vocab13 digits, MSD/LSD order, carry-token design. GEARING = sampler, curriculum, schedules, verifier standard.

## Attribution candidates for a3 failure (rank them, with the observable that decides)
A. **Loss dilution**: 1 sampled target/row ⇒ each B1 trace token-position gets ~1/5 of draws vs a1's single answer token getting all; traceAcc 3% = trace never supervised enough.
B. **Dose**: 38,400 draws vs peers' 500k–1.78M; a3 may simply be pre-cliff (tiny-math cliff 357k→1.78M problems; CoT-Arith k1@2k problems but ×50 epochs).
C. **Parent interference**: parent lineage is MSD-silent; B1 demands LSD-first trace emission — format conflict at init (TokenMix cold=0% precedent).
D. **Format/size floor**: B1 at 100K under any trainer fails; starlab's success is STaR-loop-driven, not format-driven (its round-0 supervised-only acc was 6.5%).
E. **Sampler interaction**: a3 inherits cellbalanced (a2<a1 on seen seeds) — maybe sampler hurts and a3=a2-sampler penalty + format penalty stacked.

## Questions
1. Rank A–E with numbers. Which single observable in existing receipts (traceAcc 3.02% both seeds identical?, units 21–25%, invalid rates, checkpoint zeros, per-digit pattern) most discriminates your top-2? State the estimator (which contrast, which CI rule) for your decisive arm.
2. Decisive next arm (ONE variable): PyTorch full-loss a3 at matched draws (38,400 rows, answer-token loss) vs same but ×10 dose vs fresh-init a3 TF.js vs a3-unstratified vs STaR-on-a1-checkpoints. Pick one, define success/kill numbers in advance (exact %, traceAcc %, units %) under doc25/26 gates, including the paired-bootstrap contrast that attributes the effect.
3. Matching rule: if PyTorch port changes supervised tokens/row from 1 to ~5 (B1) / ~3 (a1), what is the honest budget unit — draws, supervised tokens, or wall-clock — and what step count follows? Give the arithmetic.
5. **Latest edition?** Is the starlab-class stack (PyTorch from-scratch + visible B1 trace + STaR loop) the latest edition of reasoning/cognition improvements at ≤1M, or superseded — latent recurrence (TokenMix: 99.90% @49.5ms vs visible CoT ~99.9% @389.5ms, answer-only 82.0%), m-ladder theory (CoT-Arithmetic), filler/pause tokens (protoreasoning content ablation), separator-slot silent compute (2610.06605: 1%→89% no CoT)? Name the frontier mechanism per axis with receipt numbers. What would a 'latest edition' have to beat (starlab STaR 58.2% vs matched control 10.5%)?
6. **Engine upgrades, light→deep:** for each part — propulsion, fuel, body, engine-type, metals, gearing — rank the ONE best upgrade now: expected effect (pp on primary exact / traceAcc), cost (GH-minutes/cell, work), risk (breaks HR-081/083 comparability?), evidence receipt. Then name your single FIRST upgrade overall and its part.
7. FORECAST: P(decisive arm hits pooled exact ≥20% AND traceAcc ≥50% (if trace arm) under pair-disjoint primary) with 80% interval.

## Reply format (required)
- Opening: attribution ranking (≤5 lines) + top discriminator observable + its falsifier.
- Decisive arm: exact spec (init/stream/format/loss/steps/seeds) + pre-registered success/kill thresholds + attribution contrast.
- Engine line: your single first upgrade (part + spec + expected effect in pp).
- FORECAST line with probability + 80% interval.
- Sources list (primary sources only: arXiv IDs / repo names you actually rely on).
- End with exactly one of: SATISFIED-YES (you endorse the decisive arm as specified) or HOLD (numbered open items, each closable in one line). No fabricated numbers; flag missing numbers (gated verdict pending GH evals).
