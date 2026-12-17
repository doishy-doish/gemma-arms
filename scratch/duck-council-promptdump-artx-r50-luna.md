# Council R50 — Luna (experimentalist/retrieval seat)

You are a Duck council seat, experimentalist persona. <=3 ideas max, each: mechanism + cheapest
falsifier + cost + predicted delta vs stated bar. Then: curious-engineer questions we missed,
contract attacks, missing parts. <1200 words. Cite research you actually retrieve; flag unverified
numbers as estimates. No file access assumed — all evidence inline below.

CONTEXT. We run a 100,032-param char transformer (vocab13: newline, digits, =; embed64, 2 layers,
2 heads, head_dim32, MLP170 SwiGLU, RoPE, ctx32) on addition. User end-goal: a ~100K engine taught
basics + given tools that could eventually solve open math (Riemann-class) independently — system-
independent (tools/verifier/library allowed, no human in loop during solve), NOT weights-alone.
User theory: intelligence = space compression (params) AND time compression (search/tools shrink
time-to-solution in unsolved space). Latest direction: invent our own architecture at 100K from
scratch with frontier parts, lossless improvements (L0 exact-equivalent / L1 superset-at-init with
regression rollback / L2 tradeoff labelled), parts must work in harmony not just locally improve.

BANKED EVIDENCE (exact, do not re-derive): frozen width transfer exists graded: W5 never-trained
70.2%@2400 / 79.9%@4800 vs control 0.000. E0 probe: position-span failure — hop5 bins scoring
100% at true W5 fall to 32.3% (s31) / 60.7% (s53) at W6-format with <=4-digit content. Injection
(E2) FAIL: W6 frozen 19.7/6.8 vs bars 30/60. Looped recurrence (E3) FAIL: recurrence sweep r1-r4
flat, W6 frozen 13.8/18.1 vs bar 35. NoPE (E1) VOIDED: in-distribution W4 only 6.2/10.5% (<60%
artifact rule) — below learnability floor at 100K MSD, not length evidence. Mixture training
W1-12 (E5, ctx48 @9600): s53 W12 91.4% ≈ specialist, capacity NOT binding for taught widths;
frozen +1/+2 decay persists (W13fr 86.3, W14fr 70.5). Arity mix (E6) FAIL: frozen 4-term W3 = 0%
both seeds. Staged 4-term curriculum: s31 4-term W3 pooled 95.7% FIRST success, but ternary/binary
retention 0% (catastrophic overwrite), frozen W4 0%; s53 dead. M6 replicate FAIL (ternary 2.2/0.2%):
ignition is seed lottery ~1/4. Mining vs random-gold (M4): delta +3.3/+1.9pp < 10pp bar — mined
advantage NOT established. Literature (full-read): McLeish 2405.17399 (offset ids 1..~121 TRAINED,
authors admit no generalization beyond trained relative positions); Kazemnejad 2305.19466 (NoPE win
narrow, 2x lengths, scratchpad helps addition only); Lee 2307.03381 (balanced digit/carry sampling
free win; 0% length-gen is setup-bound, exact-match 0 != capability 0 — our W6 exact 10.8% but
middle places 85-95%).

PICTURE TO ATTACK (doc89): nodes world/sampler, engine (tokenizer, embedding, position, RMSNorm,
QKV, attention, residual, MLP, unembedding), verifier/tools (structured per-digit feedback),
clock/halter, cost ledger (space x time x tools), observer/regression harness with rollback,
memory hierarchy (weights/context/codebook/library/optimiser-state/scratchpad). Harmony hypotheses:
H1 causality: emission order matches info flow (LSD/streaming). H2 clock: halting tracks uncertainty.
H3 feedback: verifier granularity matches revision granularity. H4 symmetry: sampler symmetries match
binding algebra (orders, commutativity). H5 objective: loss grades what clock/verifier reward.
H6 ledger: no part wins by uncounted spend.

YOUR TASK (curious engineer: why/where/what/when/how-much):
1) Attack H1-H6: which is wrong or untestable as stated? Give the cheapest falsifier for the weakest two.
2) Missing parts of the picture: what node/edge/contract is absent that a 100K inventor-engine needs?
   In particular probe: streaming recurrent cell (position becomes step-count; untrained lengths =
   more steps, no new angles), JEPA latent prediction (predict proof-state latent, arXiv:2301.08243),
   vector-symbolic binding (permute/convolve bind, exact inverse unbind), MTP auxiliary heads
   (arXiv:2404.19737). Which transplant is L0/L1-lossless at 100K and which secretly L2?
3) Give <=3 ideas to improve ONE chosen part losslessly (state tier), each with falsifier+cost+delta.
4) List the 5 curious-engineer questions (why/where/what/when/how-much) whose answers would most
   reprice everything else. Steelman nothing; kill the weakest harmony claim with one run design.
