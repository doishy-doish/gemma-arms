# Council R73 — adjudicate doc176 data: QK tradeoff, Lion death, sim v3 + trust ladder (HALT-R tiny-LM)

You are Luna (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute any quoted number you rely on; VERIFY PASS/FAIL per item), then FORECAST + SATISFIED verdict at end. Stamp: promptdump-artx-r73-luna.

## Context (measured, GH wave follow-up; E64 hidden=64, 100,032 params; 963 is a stale token hint from prior rounds — ignore except as checksum string)

2-layer transformer, vocab 13, arithmetic traces T1 direct-MSD / T2 carry-digitwise / T3 carry-chains. stag = staggered RoPE homotopy anneal (600 steps). Optimizers: NorMuon (polar), Adam, Lion (new). Frozen denominators: own44 n=30 (seed4242), fresh44 n=60 (seed2026). Doc176 ran a pre-registered send protocol: predictions written BEFORE dispatch, scored after; trust ladder L0 advisory → L1 needs ≥3 consecutive held-out hits within ±1 LOO-SD band (bands must exclude trivial region).

## New measured data (doc176 S1/S2/S2b, all bin-verified, params 100,032 every receipt)

S1 QK-norm (weightless RMS-norm of q/k per head; T1 stag cold NorMuon warm-init 1500, seeds 9201-9203):
- noqk fresh44 {36,49,49} median 49, mean 44.7, own44 {17,28,27}; @1000 own {3,24,19}.
- qk fresh44 {43,44,49} median 44, mean 45.3, own44 {22,23,25}; @1000 own {24,26,23} — ALL ignited by 1000 vs noqk 1/3. step0 own44: qk=1 vs noqk=28 (QK-norm destroys warm function at init).
- joint(T1+T2+T3)+qk fresh {25,37} vs joint banked {46,45}: QK hurts joint.
Pre-registered: median-delta [0,+10] MISS (−5), joint+qk [45,55] MISS, ignition-earlier HIT. F4 check: T1stag s9203 noqk actual 49 vs doc175 pred 40±wide[29,54] HIT (wide).

S2/S2b Lion (sign update c=0.9m+0.1g, m←0.99m+0.01g, wd=0; global clipGrad norm≤1 applied BEFORE lionAll in code):
- lr 1e-3, 3e-4, 1e-4 × seeds 9201/9202: fresh44=0, own44=0 in 6/6 arms, tf44 1.47–1.89 (never learns).
- Adam control same seeds/lr(1e-3)/stag/clip: fresh {49,20}, own {28,11}, tf {0.091,0.501}.
Main claim: Lion dead in this regime (not lr tuning). Code-verified formula is standard; clip is a positive global rescale before dispatch.

Sim v3 (ridge, n=55 arms incl S1/S2): LOO MAE 11.48, SD ±13.57. Weights: optLion −22.4, qk +9.0, jointXqk −6.2, joint −0.46 (ridge shrinkage persists vs residual-implied +16–20), initFresh −18.2, armT2 −19.9. Sim v3 futures: F1 joint3000=34.8, F3 jointFresh=13.8, F5 T2wd8@3000=14.5, F6 joint s9203=32.1. Doc175 corrected futures (traj-model): F1≈47±7 (traj plateau: joint s*=920 τ=40 ceiling ownA=21.8 vs T1-single s*=1000 τ=80 same ceiling), F2≈47, F3≈17±14, F5≈3, F6≈45. Trust stays L0: 0 qualifying hits (S2b bands [0,35]/[0,40] hit vacuously = no point).

Partner (fresh investigator) run on this data was flawed (misread pre-registered S3 build as implemented claim; never saw Lion body) — Main audit agrees its S3 "refuted" verdict is void; its verified residue: QK flag/default-off and Lion entry exist, 73 dalloc sites baseline.

## Questions

Q1 QK RULING: by dose-to-criterion (ignition step) QK wins single-format (3/3 by 1000, tighter variance) but by final fresh median loses (−5) and destroys warm init (step0 1 vs 28) and hurts joint. Sim says qk +9 (contradicts median). Rule: QK default for single-format? off for joint? What single metric governs defaults in this program — ignition step, final median, or mean? Give the falsifier arm (e.g. QK at fresh-init removes destruction cost) + your predicted number.

Q2 LION MECHANISM: rank explanations: (i) sign-diffusion: per-coordinate ±lr steps with flipping signs under low-SNR gradients during anneal collapse = random walk, no directed progress; (ii) lr-scale semantics (weakened: Adam at same lr/clip/stag got 49/20); (iii) clip×sign interaction (clip is positive global rescale; sign(c) invariant except history-mixing weights); (iv) missing per-coordinate adaptivity/polar preconditioning during collapse. Falsifier: Lion at id-pos (no anneal), 2 seeds — predict fresh44 number under your top mechanism, and say what result would falsify it.

Q3 SIM + TRUST AUDIT: v3 joint shrinkage (−0.46) means sim-only ranking would deprioritize our best arm (joint 45–46) — corrected futures override it. Re-forecast F1–F6 with S1/S2 data included (your numbers). Attack the trust ladder: ±1 LOO-SD (±13.6 on 60) is a 27-wide band — too wide to earn trust? Does F4's [29,54] hit count? Propose revised L1 criteria (band rule, consecutiveness, trivial-region exclusion) or defend current.

Q4 S3 BUFFER REUSE DESIGN (next build, pre-registered bit-identical goldens, wall −10–25%): per-thread pools replace per-item calloc/free in forwardAll/lossGrad (73 dalloc sites; FwdCache per item; OpenMP item-parallel). Risks: dalloc is calloc — reuse drops zeroing, any stale read diverges; layer-chain aliasing (L1 xIn points into L0 xOut). Is bit-identical sound? What extra gate catches stale reads (e.g. canary-fill run)? Is −10–25% wall plausible (fb is ~30% of step; polar dominates NorMuon arms)?

Q5 NEXT QUEUE RANK by intelligence gain per compute-minute: S3 buffer (speed only), trajectory marks to 3000 on joint+T1 (fires F1/F6), Lion id-pos falsifier, QK fresh-init, MTP aux heads (build+gradcheck), exact Kronecker GN. One falsifier number each.

FORECAST revised F1–F6 (your numbers), then SATISFIED YES/NO: is sim v3 + trust protocol decision-grade for choosing next arms now? VERIFY block first. No new training proposed without a falsifier number.
