# Council R74 — together-or-not, best single addition, bottleneck, better metrics (HALT-R tiny-LM)

You are Haiku (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute quoted numbers; VERIFY PASS/FAIL), then FORECAST + SATISFIED at end. Stamp: promptdump-artx-r74-haiku.

## Context (measured; E64 hidden=64, 100,032 params; 963 = stale checksum string, ignore)

2-layer transformer, vocab 13, traces T1/T2/T3 arithmetic. stag=RoPE homotopy. NorMuon mainline. Thesis: span up / dose-to-criterion down at fixed 100,032 params. ~22s/arm @1500 (GH wave). own44 n=30, fresh44 n=60.

## Banked facts
- Joint T1+T2+T3 @1500: fresh {46,45} seed-stable, ignites by 1000; traj: joint s*=920 tau40 ceiling own21.8 = T1-single s*=1000 same ceiling. Joint = speed+stability, not peak. By 3000 joint med46 ~= single med47 (dose erases edge).
- tern retention 0/60 in ALL stag arms = open wound.
- Settled: QK-norm OFF (hurts joint); Lion dead under stag, alive id-pos (med38); digit-weighting dead; warm polar poisons stag (cold default); fresh-init ~0.
- Untrained loop destroys W4 28->10->2 over iterations (hr154): loop must be trained as loop.
- Curvature (hr165): indefinite, |lambda| 0.03..90. Blind Newton sign-wrong.
- Seed chaos: single-seed fresh SD ~15-20. Multi-seed median + ignition step = unit.

## Unbuilt queue
(a) MG5-v2 loop K=3: tied passes + input injection + deep supervision .2/.3/.5 + blend a 0->1 (L0 init, +0 params).
(b) Shared-head MTP t+2 (+0 params, anneal-out dial).
(c) Derived filter from lambda(sigma) curve (polar cost); exact Kronecker GN behind (2-5x cost).
(d) Retention-by-replay via --arms (zero build); EMA/snapshot teachers behind.

## Questions (short answers, numbers required)
Q1 TOGETHER OR NOT: rank loop+MTP, replay+loop, filter+loop, MTP+replay as helps/hurts/neutral + mechanism + falsifier number each.
Q2 BEST SINGLE ADDITION: pick exactly ONE of (a)-(d) next. Predicted ignition s* + fresh44 median (falsifier-ready) + cost. Defend vs runner-up in 2 lines.
Q3 BOTTLENECK: binding constraint now? One research-backed better answer (fetch real sources, no guessed IDs) + 100K-scale test.
Q4 METRICS: ONE new measurement that would change a decision: definition + cost + decision flipped.

End: FORECAST your Q2 numbers, then SATISFIED YES/NO: metric stack decision-grade? VERIFY block first.
