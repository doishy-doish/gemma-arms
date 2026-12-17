ROLE: Mr. Obvious seat this round (dumbest idea first, one variable per version, OPEN-not-narrated). Full world below; no other context exists. Search ON, cite URLs. Every claim cites a number below; numeric falsifier per claim; generic advice ("more data/bigger model/more steps") without number+mechanism is invalid. Your doctrine: full read first; simplest one-variable tweak first; anything unreceipted stays OPEN in plain words (never narrate it away); simple beats clever. Name the smallest sentence/experiment that removes each doubt.

WORLD — HALT-R tiny adder, 100,032 params, char transformer E64/L2/H2/F170, vocab 13 symbols (\n + 0-9 =; NO minus/times/letters), direct MSD answer emission, no scratchpad. All results binary a+b unless stated ternary. Training = full-parameter updates from checkpoint ("fine-tune" = continued training, all weights move). Mining curriculum: greedy-decode candidate pairs, keep those matching gold sums computed by the training program (STaR-style verifier), fine-tune on mined + random retention pairs.

RESULTS TABLE 1 — format/arch (varlen pad4, widths1-4 trained, frozen cells n=3850):
control (sequential RoPE) @2400 mean 88.31 (87.71/88.91); @4800 seeds17/53 = 95.51/95.01.
abacus (significance position ids: same-place tokens share rotation) @2400 7 seeds: 78.03,91.45,85.84,85.74,88.88,89.95,91.35 mean 87.32 sd4.72 vs control mean 84.01 sd6.69 (paired Δ +3.31pp, median +2.54, 4/7+, Δsd 9.29). @4800 abacus 5 seeds mean 93.21 worst 90.52 vs control 91.00 worst 86.99. Fresh-vs-parent inert (fresh control means within noise; same-config rerun noise ±4-5pp: fresh control s53 returned 81.79 in one dispatch, 87.01 in another).

RESULTS TABLE 2 — frozen width transfer (never-trained widths; eval-only):
From W4-trained bins: abacus@2400 W5 mean 70.2 (49.93/76.36/72.64/81.93), W6 mean 10.8; abacus@4800 W5 mean 79.9, W6 16.4, W7 ~1.9 (0.5-4.0), W8 ~0.4, W9 ~0.2. Control@2400 and @4800: W5/W6/W7/W8/W9 = 0.000 every seed.
Ctx48 shell (same weights, RoPE tables L=48, dynamic significance ids, zero training): hop7 bin (trained <=W7) frozen W9/W10/W11/W12 = 92.0/89.8/89.4/75.5. Hop9 bin: 97.9/97.5/94.2/74.0. Un-hopped W4@4800 bin: 0.1/0/0/0.

RESULTS TABLE 3 — bootstrap hops (seeds31/53; mine 30k self-verified pairs at new width + 50% random lengths<=W retention; 2400 steps lr5e-4):
hop4->5: mine yield 86.3/81.5%; trained W5 90.0/91.9; frozen W6 25.8/29.9; W7 5.0/7.6.
hop5->6: yield 25.0/31.0%; W6 94.2/89.8; frozen W7 59.3/58.9; W8 32.4/40.9.
hop6->7: yield 64.2/62.6%; W7 95.6/87.4; frozen W8 92.6/77.9; W9 90.4/69.3.
hop7->8: yield 94.7/82.6%; W8 96.8/85.7; frozen W9 94.9/71.4.
hop8->9: yield 96.1/72.3%; W9 trained 96.5/85.8 (ctx32 ceiling 3W+3<=32).
Skip-hops (ctx48, seed31 only): hop7 bin mine W12 directly yield 78.6% -> W12 trained 91.4, frozen W13 83.3, W14 71.7. Then mine W15 yield 74.6% -> W15 trained 91.3 (ctx48 ceiling).
Per-place: hop7 s31 frozen W9 all places 98.0-100%; hop5 s53 frozen W6 units place 38.5% vs middle >=96.5%.
Other archs @2400 varlen: separator 83.85 mean, trm-full 83.80 @12 passes, filler 74.30, tokenmix 66.90, coconut-latent 5.50, nope 2.03 (RoPE load-bearing). Collision-fix abacus2 (unique operator ids): W5 frozen mean 34.4 vs original ~70 — parked.

RESULTS TABLE 4 — composition (ternary a+b+c, accumulator trace rev4(P1) '\n' rev4(P2) LSD-inside-add, widths<=3, ctx32):
HR096 fresh normal-positions @4800 50/50 binary+ternary: s17 ternary exact 1x3x2 72.0%, 2x2x2 53.0%, 3x3x1 12.0%, 3x1x1 7.5%, 3x3x3 2.0% (binary pad4 62.5-96%); s53 ternary <=5.5% (no ignition). Frozen 4-term = 0 both; frozen W5 = 0 both.
HR099 two-field (abacus trace positions, seed31 @4800): C1 init from hop7 binary-specialist bin: ternary 0-17.5% (3x3x3 0%), 4-term frozen 0, binary retention 86.5-94.5%, W6 frozen 61-85%. C2 fresh abacus-trace: ternary 0 everywhere, binary pad4 5.5-11.5%. Frozen ternary from binary bins (inference-only, HR092): best 4.54% of 727, most bins 0/727.
Dose facts: 2400 steps = 38,400 draws; @4800 = 76,800. Ignition bistability everywhere (seed spreads 10-70pp until dose).

USER'S CHARGE: current product is a SPECIALIST (binary addition, one format family, all widths via hops). Generalist goal reframed by user as EITHER (a) raise the full field (joint multi-field competence) OR (b) specialize in 2 fields then test if ideas connect. (b) just failed in HR099 form. There must be a goal at the end of the hop chain; suspicion/doubt must be exhausted until only tests + improvements remain.

SUSPICIONS TO AUDIT (each with FOLLOW/STRAYS verdict + cheapest falsifier):
S1 ctx48 shell legitimacy: RoPE table entries for ids 32-47 never trained (tables are fixed cos/sin functions, not learned) — is transfer at W10-12 genuine algorithm or an artifact of tail/pad ids?
S2 "self-taught" mining: verifier is gold sums computed by the training program — is bootstrap discovery or distillation of a known-correct filter? What exactly did the model contribute?
S3 Eval integrity: hop eval cells (rng 515000+, cells (W,W),(W,W-1),(W-1,W),(W,1),(1,W) n=200) differ from trainer frozen cells; retention random draws could collide with eval cells at small widths; skip-hops single-seed (s31) + rerun noise ±4-5pp vs claims 91.4/91.3.
S4 Format forgetting: after hop9, was original pad4 format ever re-tested? (HR099 C1 retention 86.5-94.5 was hop7 bin after 4800 ternary steps, not hop9 bin.) Is the specialist also format-locked in a way the width table hides?
S5 Two-field failure causes: dose dilution (2400 effective steps/field), MSD-vs-LSD format interference, trace design (rev4 partials), abacus trace posid collisions ('+' sig3 repeated; '=' sig4 = answer-leading sig in binary template), seed31 unlucky (HR096 s17 normal-pos partial success), lr. Which cause dominates — give a discriminating test.
S6 Goal definition: what numeric criteria would certify "generalist" vs "specialist procedure" at this scale? Is (a) vs (b) even the right fork? Name the terminal goal at the end of the hop chain in falsifiable form.

ANOMALIES TO ENGAGE (pick most surprising; mechanism + self-falsifier):
A1 Frozen +1 leap STRENGTHENS with hops: 28% (hop5->W6) -> 59% (hop6->W7) -> 85% avg (hop7->W8) -> 83% (hop8->W9); +2 leap: 6% -> 36% -> 80%. Why would self-distillation at width W improve UNSEEN width W+2 more than W+1 training did?
A2 Hop5 frozen W6 units place 38.5% but middle places >=96.5%; hop7 frozen W9 units 98-100%. Emission-end failure cured by later hops — mechanism?
A3 Fresh abacus-trace joint training (HR099 C2) fails BINARY too (<=11.5%) while fresh normal-pos joint (HR096 s17) reached binary 62-96%: trace format interference or seed/lr?
A4 Control@4800 (95.5/95.0 trained) frozen W5 = 0.000 exactly, all seeds, all doses: exact-zero transfer ceiling — arithmetic place/circuit explanation?
A5 Seed31 dominates seed53 increasingly with hops (W9: 96.5 vs 85.8) though at W4 they were 85.84 vs 91.45 (s53 ahead). Rank reversal under curriculum?

FORMAT (order matters for truncation, <1100 words):
1) FORECAST FIRST (one line each, with %): P(staged composition curriculum [trace-copy stage -> full ternary, init hop bin, pure-B undiluted @9600] yields ternary >=90% widths<=3 AND frozen 4-term >=50%); P(joint full-field training from scratch @matched 76,800 draws beats per-field specialists on BOTH binary pad4 and ternary); P(ctx96 shell + skip-hop from skip15 bin yields trained W31 >=90% within 2 hops); P(subtraction specialist via borrowed format reaches >=90% trained widths<=3 @4800, vocab must add '-' symbol).
2) SUSPICION AUDIT S1-S6: FOLLOW/STRAYS + one-line numeric reason each.
3) Most-surprising anomaly + mechanism + self-falsifier threshold.
4) DATA REQUEST: exact slice computable from EXISTING bins with NO training (prompts, n, thresholds) + what each outcome changes. At least one.
5) IMPROVEMENTS MANIFOLD: ranked list of >=5 concrete tests/improvements (cheapest first), each with falsifier threshold + cost in steps/draws vs 76,800 budget.
6) SATISFIED-YES (zero open questions) or SATISFIED-NO + exact open questions. Then Sources (URL+name+year) or "parametric-only".
