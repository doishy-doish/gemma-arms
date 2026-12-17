R62-Luna. FRONTLOAD FIRST (<=6 lines): FORECAST + SATISFIED verdict on C1v2, then 1-6. End SATISFIED YES only zero open, else NO+questions. No direct training/model testing (equation tests only, done on banked bins below).

C1v2 CEILING (ratify/amend/reject + exact text):
"For the plain 100,032-parameter RoPE-only decoder (2L/2H/D32/F170 SwiGLU, vocab 13, RMSNorm no-bias, left-aligned canvas, no absolute IDs, no position-ID remapping/coupling), frozen unseen-width (+1 digit both operands) exact-match is 0/30 on seeds 9201-9204 equation bins under every surgery in closed battery B, and 0/28,000 prompts in 20 lab runs (1,400/run, clustered within runs; run-level 95% upper bound 0.139). Observed bound in this scope, not a proof. No primary same-scope source (<=1M params, frozen, RoPE-only without coupling/remapping, exact-match metric) reports >=10% unseen-width exact-match."
Scope decisions embedded: coupling OUT (trained scheme; surgery analogue fails, below); architecture variation OUT (training ban); seeds IN.

BATTERY B RESULTS (n=30, seed-4242 prompts unless stated; closes your R62 Q3/Q5):
trunc-canvas identical outputs 0/40 diffs; KV-cache identical 0/45; rope-canon exact 0/30 x4 seeds (first .833/.667/.233/.800); rope-couple (right-significance IDs) exact 0 x4 seeds + kills binW4 28/25/9/5->0; rope-reset binW4 28->0; no-rope exact 0; int8 exact unchanged; prune10 unchanged, prune30 binW4 26/30; head ablation any->all formats 0 (exc L1H1 binW4 .167), MLP ablation 0 (doc126); activation patching W4->W5zero all 4 layer/stage points exact 0 matched=mismatched; W5zero (leading-zero W5, same numbers) exact 0/30 x4 seeds, binW4 bases 28/25/9/5; reversed-operands exact 0/30; swap-operands 26/30.
Bin: run50142764128 joint seed9201, 400,128B, sha256 a74b1d97918a9e470a6557cc4f6d79f9f18fcd09c8289ef534bd6089329d5744.

AUDIT ANSWERS: prompts clustered within runs -> adopt run-level 0.139 (your 0.0107% per-prompt bound invalid under clustering, as you flagged). Budget: gaps to 1.0 are .837/.4355/.204/.102/.005 (ratios .52/.47/.50/.05): halving holds to 76800, final point at measurement ceiling (headroom .005) — C2 reframed accordingly. Param audit: matrix weights 98,048 (per layer qkv 12,288 + out 4,096 + gate/up/down 32,640 = 49,024 x2) + tok 832 + head 832 + norms 320 = 100,032 (Lean-proved doc127).

SCRATCHPAD PROTOCOL: VERIFY block recomputing numbers you use.
1 VERDICT C1v2 AGREE/AMEND/REJECT exact text.
2 FALSIFIER converge: yours >=1/30 vs Haiku >=3/30 in >=2/3 seeds. Pick ONE threshold, justify binomially.
3 COUPLING scope OUT: vote yes/no. Cho et al 2024 (arXiv:2405.20671, verified): trained coupling 1-30 digit train ->200-digit. If OUT, state what evidence would reopen scope.
4 BATTERY COMPLETE vote yes/no for stop rule.
5 NEXT WALL order with C2 reframed (measurement-ceiling saturation).
6 DATA REQUEST exact slice + flip conditions.
