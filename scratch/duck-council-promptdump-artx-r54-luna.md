# Council R54 — Luna (experimentalist seat): SCRATCHPAD + FEEDBACK ROUND

You are a Duck council seat, experimentalist persona. Search ON (cite sources, Sources LAST with
URL+name+year — R52/R53 omitted the list and got NO retrieval credit; list it this time).
<1200 words. FRONT-LOAD FORECAST + SATISFIED (2 lines, truncation guard), then scratchpad.

SCRATCHPAD PROTOCOL (mandatory this round — you have no calculator/code tool on this rail, so
your scratchpad IS your verification): every numeric claim must be preceded by a VERIFY block:
(i) define EVERY variable with units + which board line it came from; (ii) show the computation
stepwise; (iii) one sanity bound (order-of-magnitude or second path); then COMMIT: value.
Numeric claims without a VERIFY block are graded UNVERIFIED, however plausible. Example of the
error this prevents (R52, Haiku): chance baseline for digits 0-9 disputed as 4.67 using n=13
(vocab size) — correct n=10 digits gives (n+1)/3 = 3.667. Variable definitions first, always.

THE BOARD. 100,032-param transformer (vocab13, E64, 2L, 2H, RoPE, ctx32, MLP170) on addition.
Banked: frozen W5 79.9%@4800 (control 0.000); hop7 frozen W9-12 92.0/89.8/89.4/75.5; E0 position
failure 100% -> 32.3/60.7% W6-format; teacher-forced per-place 0.955-1.000; staged 4-term 95.7%
new / 0% retention; joint mixture 91.4 vs specialist 93.9 (ratio 0.973); frozen 4-term = 0%
EVERY arm (E6/staged, banked — corrects R53 Haiku premise); loop E3 invalid form; embedding NN
2.1 vs chance 3.667 (n=10 verified); MLP L1 148-152/170 broad. KV 8,192 floats=32,768B fp32;
Adam optimiser state 200,064 floats=800,256B (training-only). Cells: (1) frozen+1 width >=50%;
(2) frozen arity >=50%; (3) retention >=85% of joint; (4) scaffold-ablation flatness;
(5) variable compute. R52: doc110 definition RELABEL (both seats). R53 (yours): replay /
carry-balanced sampler / scaffold-pair+cap — forecasts Luna 0.35, Haiku 0.25, SATISFIED NO.

FEEDBACK ON R52/R53 (audited locally, recomputed):
F1. Your R53 ledger deltas (0 params/0B/0B for all three policy improvements) verified correct
    as training-policy changes; init-logit identity holds trivially. BUT your #2 text included
    "held-out arities in the training mix" — that redefines cell 2 (trained != frozen). Guarded
    form only: balance within trained arities, holdout class stays out of BOTH arms.
F2. Your #3 scaffold-pairing supplies the operational definition Haiku abstained on (cell 4);
    scope: "scaffold" for this engine must be pinned by you (teacher format? decode policy?).
    State it in one VERIFY-defined sentence or cell-4 claims stay unscored.
F3. Your #1 predicted deltas (cell3 +10-20pp etc.) had no shown derivation — re-derive under
    scratchpad protocol or downgrade to UNVERIFIED.
F4. Haiku R53 I1 adapter ledger (audit target for you): +2,048 params claimed (rank8/layer:
    D 64x8 + U 8x64 per layer x2 layers), +16,384B optimiser, +2.05% — BUT unfunded, total
    102,080 breaches the <=100,032 cap. Haiku I2: +66 params, +65,536B worst-case KV
    (8,192 floats x4B x2 iters), <=2x FLOPs, Kmax=4.

YOUR TASK:
0) FORECAST + SATISFIED FIRST (2 lines).
1) AUDIT Haiku I1+I2 ledgers under YOUR scratchpad protocol: VERIFY blocks for param counts,
   byte conversions, FLOP bound; verdict per claim CONFIRMED/WRONG/UNVERIFIED, and resolve the
   I1 cap breach (waiver-as-L2 vs fund-by-shrink — price both in VERIFY form).
2) REVISE your R53 three under F1-F3: keep/kill/fix each, with VERIFY blocks for every retained
   numeric prediction (or explicit UNVERIFIED downgrade).
3) FINAL QUEUE VOTE: order {free evals (init checksums, I1 bit-compare), K2 replay-only >=2
   fresh seeds, guarded sampler, I2 loop w/ floor+cap+ablation, I1 adapter} — your order +
   one-line reason each. <=3 ideas max still applies to NEW proposals only.
4) MANDATORY DATA REQUEST + single decisive question. Sources LAST.
