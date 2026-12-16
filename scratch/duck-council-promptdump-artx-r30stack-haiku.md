# Council R30-STACK — Haiku seat: our stack vs the smallest-found stacks, which shows more promise?

You are the Haiku seat of an external council for a tiny-LM arithmetic research loop. Receipt-clean seats only: every number below is from banked receipts or verified repo files (GitHub API, 2026-12-16); check claims against them, do not invent numbers. Oss seat excluded (documented fabrications). Goal is CONSTRUCTIVE: decide which stack direction makes a 100K tiny LM learn 2-digit addition and eventually Think→Refine→Act. Emphasis for this seat: estimators, matched budgets, and falsifiable predictions — attach a number or a kill-condition to each claim.

## Our stack (HR-083, doc25+26+30)
Parent 100K SHA 8edc86a2…30b9c (E64/L2/H2/F170=100,032 params, RoPE rev2, RMSNorm, SwiGLU, ctx32, vocab13 [`\n`,`+`,0-9,`=`]). Trainer: TF.js 4.22 CPU on GH Node22 runners; Adam lr.001 constant; batch16 rows; **single sampled target position per row** (16 supervised targets/step, rest of forward discarded); 2400 steps; 38,400 draws/cell. Init: **arithmetic-parent continuation** (parent trained on 3,332-pair 00–49-range lineage). Stream: range-complete 00–99 pairs excl primary = 3,850 pairs, cell-balanced sampler in a2/a3. Formats: a1 silent pad3 MSD direct; a3 B1 = (digit,carry-out)×2 LSD-first + `=` + varlen answer. Eval: pair-disjoint primary (max-operand≥50, 1,200 clusters/4,764 oriented), 5 seeds, paired stratified cluster bootstrap, per-digit gates M1 (hwReq hundreds ≥50%) / M2 (rest-tens ≥60%), underfit gate, frozen decision partition (precedence HOLD-INVALID≻KILL≻PROMOTE≻HOLD).
Measured throughput: ~1.0–1.4 steps/s, 37–55 min/cell on GH CPU, ~16–22 supervised tok/s.
HR-083 status at writing: 12/15 cells done; a3×{47,53,67} still training (slow runners). Preliminary primary exact @2400 (3 seeds/arm seen): a1 silent-direct 29.0/48.6/58.1%; a2 +cellbalanced 21.0/22.7/24.0% (HR-081 baseline 0/4,764 all arms). a3 + verdict pending — say if missing numbers block a claim.

## Smallest-found stacks (verified)
- **starlab (GitHub Lesereingrape/starlab): 103,055 params**, PyTorch CPU laptop, from scratch. 2-digit addition, prompt `a1 a0 + b1 b0 =`, target **`o0 c1 o1 c2 o2`** (digit+carry LSD = our B1 exactly). STaR loop (k=8 drafts temp1.0, verifier-keep, gold seed 240 ex, 6 rounds): held-out 6.5%→**58.2%** (3 seeds); matched-compute frozen-gold control 10.5% (5.53×). **Seed bistability: finals 13.6/70.1/90.9%** (round-0 acc 2.9/6.4/10.2%). Whole study 15–18 min laptop CPU. n=3 seeds, pstdev, no pair-disjoint operand gate.
- **ChainOfThought-Arithmetic (GitHub Neil-Deshpande29): body 100,736 params** (same body every format), PyTorch, from scratch, embed64/L2/H4. 3-digit addition, reversed answer; formats by choices/step m: split/k1/k2/direct. 10k problems×50ep×5seeds: split **100%**, k1 **100%**, k2 99.93%, direct **8.33%**. Data thresholds: k1 @~2k problems, k2 @~5k, direct 18% @20k (more epochs on same problems only memorizes direct). AdamW 2.5e-3 bs256 cosine, **loss on answer tokens only** (full forward). ~30s/run claim.
- **tiny-math (GitHub Its-Atharva-Gupta): 805,632** from scratch, digit vocab16, absolute pos-emb. 4-digit addition 100% (5000/5000) CoT-format @1.78M problems; bake-off @1M CoT 16.6% > L2R 15.0% > RTL 8.7%; cliff 0.2%→100% 357k→1.78M problems; 1 seed/cell; Kaggle T4.
- **Protoreasoning (arXiv 2608.04980): ~1M** Llama2-like RoPE from scratch, Dyck (not arithmetic): trace ≻ vanilla across 6 holdouts; **filler-dot ablation** (same-length content-free trace) proves content, not extra tokens, drives gain; 10 seeds.
- **Lee 2307.03381: NanoGPT 10.6M** char-level from scratch (+GPT-2 124M): plain never 100% addition; scratchpad cuts samples; arris-ismahane GitHub replica @10.6M: plain 0.00% (0/1000) vs detailed scratchpad 99.60% on 4×4 multiplication.
- **Separator-Mult (2610.06605): 4.8M** from scratch, 4×4 mult **no CoT**: space-token slot 1%→89% (1M ex, 100k steps bs128).
- **TokenMix (GitHub Beneii):** latent-recurrence vs visible CoT, carry-balanced addition: answer-only 82.0%, visible CoT ~99.9% @389ms, latent 99.90% @49.5ms; warm add3→add5 ladder 99.25% but **cold add5 0.00%** (init/curriculum load-bearing); single-seed ladder disclosed.
- 2610.09003 (49.3M total, BPE+WikiText pretrain): claims linguistic pretraining essential at their budget — contradicted at digit-vocab scale by tiny-math/starlab/CoT-Arithmetic (all from scratch, no pretrain).

Convergences to adjudicate: (i) LSD digit+carry scratchpad independently reinvented 3× (ours B1, starlab, CoT-Arith reversed); (ii) direct/silent format fails or lags at ~100K from scratch (8.3% direct) yet our a1 silent-direct already hits 21–58% parent-continued — is parent init the active ingredient, or coverage+dose (HR-081 0% → HR-083 a1)? (iii) starlab STaR is the only demonstrated ~100K think→verify→refit loop, but seed-bistable.

## Questions (generative — pick stack directions, one variable at a time; attach falsifiable numbers)
1. Per axis — framework/loss-masking/batch-schedule, init, format granularity (B1 vs m-ladder split/k1), positional encoding, eval rigor, loop extensibility — whose stack shows more promise and why? Rank, don't hedge uniformly. For your top axis claim, state the observable that would prove you wrong.
2. Attribution: what single control isolates parent-init vs coverage/dose vs format? Give the exact arm (init/stream/format/steps) and the decision number (effect size + CI rule).
3. Proposed HR-084: PyTorch port, architecture/vocab/stream/sampler/formats identical, change only framework + answer-token loss + bs256 AdamW-cosine. Define the matched-budget accounting (supervised targets vs answer tokens vs wall-clock) that makes HR-083↔HR-084 comparable, and the parity/smoke bar (logit tolerance, probe set) required before fire.
4. STaR phase-2 (starlab protocol on our a3): seeds/rounds/drafts given bistability 13.6–90.9%? Ignition predictor threshold (round-0 acc) with a number? Pool disjointness rule vs primary (pair-disjoint ≥50)?
5. Filler-trace control arm (protoreasoning): necessary now at 100K arithmetic, or defer? Exactly what estimand does it identify that a1-vs-a3 does not?
6. FORECAST: P(HR-084 PyTorch-port + STaR hits fresh exact ≥20% AND units ≥60% under doc25/26-style gates) with 80% interval. State your milestone if you disagree.

## Reply format (required)
- Opening: per-axis promise ranking (≤6 lines), top claim + its falsifier.
- Mechanism ranking with one-line rationale each (port / fresh-init control / STaR / m-ladder arm / filler control / dose / scale — rank all that apply).
- FORECAST line with probability + 80% interval.
- Sources list (primary sources only: arXiv IDs / repo names you actually rely on).
- End with exactly one of: SATISFIED-YES (you endorse HR-084 as staged above) or HOLD (numbered open items, each closable in one line). No fabricated numbers; flag missing numbers.
