# Council R74 — what works together or not, the single best addition, bottlenecks, better metrics (HALT-R tiny-LM)

You are Luna (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute any quoted number you rely on; VERIFY PASS/FAIL per item), then FORECAST + SATISFIED verdict at end. Stamp: promptdump-artx-r74-luna.

## Context (measured; E64 hidden=64, 100,032 params; 963 is a stale token hint from prior rounds — ignore except as checksum string)

2-layer transformer, vocab 13, traces T1 direct-MSD / T2 carry-digitwise / T3 carry-chains. stag = staggered RoPE homotopy (600 steps). NorMuon (polar) mainline; Adam control. Denominators: own44 n=30, fresh44 n=60. Thesis metric: span up and/or dose-to-criterion down at fixed 100,032 delivered params; wall also ledgered. ~22s/arm @1500 steps (GH, normon).

## Banked measured facts (GH waves, bin-verified)
- Joint T1+T2+T3 cold stag normon warm @1500: fresh {46,45} (seed-stable), ignites by step 1000; traj fit: joint s*=920 tau40 ceiling ownA=21.8 vs T1-single s*=1000 tau80 SAME ceiling. Joint buys speed+stability, not peak (best single fresh 54).
- Ceilings converge: own44 plateau ~24-26 across arms by 3000 steps (joint3000 fresh med 46 ≈ T1single3000 med 47 — dose erases the joint edge by 3000).
- tern retention = 0/60 in ALL stag arms (retention-under-new-training is the open wound; GIQ retention cell 0.4279 is our one nonzero generality cell).
- Settled/off: QK-norm OFF (median -5, hurts joint, destroys warm init step0 1 vs 28); Lion dead under stag (0/6) but alive id-pos (fresh med 38); digit-8x loss weighting dead; warm-started polar POISONS stag recovery (0/11 arms) — cold polar is default; fresh-init arms ~0 (QK fresh {0,0}).
- Untrained loop FAIL measured (hr154): iterating mega9201 blocks destroys W4 monotonically 28/30 -> x2 10/30 -> x3 2/30. Depth is not free at init; a loop must be trained as a loop.
- Curvature measured (hr165): Hessian along grad NEGATIVE blk0 (indefinite/saddle); dominant |lambda| 0.03..90 (~1e3 spread). Blind Newton sign-wrong; PSD-shaped (GN/filter) required, per-matrix damping from measured bands.
- Seed chaos floor: single-seed fresh SD ~15-20 points; multi-seed median dose-to-criterion + ignition step is the measurement unit. Gains so far look like REGIME SWITCHES, not increments.

## Specced-unbuilt queue (user asks: together or not? best single addition?)
(a) MG5-v2 loop: tied K=3 passes + input injection (embeddings re-added, param-free) + deep supervision every pass (w .2/.3/.5) + delivered blend a homotoped 0->1 (L0 at init vs plain model, +0 params, est ~35s/arm).
(b) Shared-head MTP: t+2 prediction reusing existing unembedding (+0 params), weight anneals to 0 if in-dist drops.
(c) Derived spectral filter f*=1/(|lambda(sigma)|+mu) from measured lambda(sigma) curve (polar-class cost); exact Kronecker GN behind it (2-5x step cost).
(d) Retention-by-replay via existing --arms (old format stays in stream), zero build. Behind it: EMA/snapshot KL teachers (2nd forward).

## Questions
Q1 TOGETHER OR NOT: rank combos (loop+shared-MTP graded at each pass; joint/replay+loop; filter+loop; MTP+replay-for-retention; loop+filter inside polar step) as helps/hurts/neutral with mechanism + one falsifier number each. Weigh banked interference evidence (joint+QK hurt, T2 format interference, digit-weighting dead).
Q2 BEST SINGLE ADDITION: if only ONE queue item gets added next, which? Predicted effect on ignition step s* and/or span (widths beyond trained) with a falsifier-ready number + compute cost. Pick exactly one; defend against the runner-up.
Q3 BOTTLENECK: name the binding bottleneck now (retention collapse? ignition delay/seed chaos? own44 ceiling ~24-26? fresh-init zero?). Research better answers with your tools (fetch/search real sources, no guessed IDs): specific methods that attack it at 100K scale + the test that would prove it here.
Q4 MORE INFORMATIVE METRICS: propose 2-3 new measurements that would CHANGE decisions (candidates: width-span fresh curve, retention-under-switch trajectory, ignition distribution over >=5 seeds, wall-normalized dose, per-position carry accuracy trajectories, logit margins). For each: exact definition + cost + which decision it flips.
Q5 RINSE-REPEAT CADENCE: attack our loop (council -> predict-before-send -> one-variable send -> score -> registry). Where is it wasteful or stalled? Propose a tighter cycle that keeps receipts honest.

End: FORECAST (your numbers for Q2's chosen item: ignition step + fresh44 median + span) then SATISFIED YES/NO: is the current metric stack decision-grade for picking the next build? VERIFY block first. No proposal without a falsifier number.
