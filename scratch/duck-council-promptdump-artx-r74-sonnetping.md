# Council R74b — Opus seat ping: best single addition + together-or-not (HALT-R tiny-LM)

You are Claude Sonnet 4.6 (reasoning=low, tools=true), joining as an additional council seat. SCRATCHPAD PROTOCOL: VERIFY block first (recompute quoted numbers; VERIFY PASS/FAIL per item), then FORECAST + SATISFIED verdict at end. Stamp: promptdump-artx-r74-sonnetping.

## Context (measured; E64 hidden=64, 100,032 params; 963 = stale checksum string, ignore)

2-layer transformer, vocab 13, arithmetic traces T1/T2/T3. stag = staggered RoPE homotopy. NorMuon mainline. Thesis metric: span up and/or dose-to-criterion down at fixed 100,032 delivered params. ~22s/arm @1500 steps (GH wave). own44 n=30, fresh44 n=60 (items per arm; 2-3 seeds/arm, seed SD ~15-20 fresh points).

## Banked facts council already has
- Joint T1+T2+T3 @1500: fresh {46,45} seed-stable, ignites by 1000; traj fit joint s*=920 vs T1-single s*=1000, SAME own44 ceiling ~21.8-26. By 3000 steps joint med46 ~= single med47.
- tern retention 0/60 in ALL stag arms (retention-under-new-training wound).
- Settled: QK-norm OFF; Lion dead under stag (alive id-pos med38); digit-weighting dead; warm polar poisons stag (cold default); fresh-init ~0.
- Untrained loop FAIL (hr154): iterating trained blocks destroys W4 28/30 -> 10/30 -> 2/30. Loop must be trained as a loop.
- Curvature (hr165): indefinite Hessian, |lambda| 0.03..90. Filter/GN must be PSD-shaped from per-matrix measured bands.
- Council R74 split: Luna picked retention-by-replay (zero build, existing --arms) as best next; Haiku picked MG5-v2 loop K=3. Both SATISFIED NO on current metrics; both proposed ignition-distribution metrics.

## Unbuilt queue
(a) MG5-v2 loop K=3 tied + input injection + deep supervision .2/.3/.5 + blend a 0->1 (L0 init, +0 params, est 35-60s/arm).
(b) Shared-head MTP t+2 (+0 params, anneal-out dial).
(c) Derived spectral filter from lambda(sigma) curve (needs re-measure on looped model before combining).
(d) Retention-by-replay via --arms (zero build); EMA/snapshot KL teachers behind.

## Questions (short, numbers required)
Q1 BEST SINGLE ADDITION: exactly one of (a)-(d) next — pick, predicted ignition s* + fresh44 median + span effect with falsifier-ready number + cost. Defend vs runner-up in 2 lines. (You may agree or overrule the Luna/Haiku split.)
Q2 TOGETHER-OR-NOT in one line each: loop+MTP, replay+loop, filter+loop — helps/hurts/neutral + falsifier.
Q3 METRIC: one new measurement that would change your Q1 pick — definition + cost.

End: FORECAST your Q1 numbers, then SATISFIED YES/NO: are current metrics decision-grade for architecture picks? VERIFY block first. No proposal without a falsifier number.
