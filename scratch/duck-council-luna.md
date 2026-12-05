# External council Round 1 brief (capped, fresh seed per run, scratch-only)

Situation: two lanes. (1) Gemma agent-harness apex6: 6 slots, S4 0B collapse is the blocker, S1 long-hint backfire, dose law F20 (3-sentence stack collapses). (2) Mass-spec CASMI26: pooled selmax 0.4819, blind 0 by construction (truth absent), staged ranker works (med 3-5) but retriever missing. Standing rules: NO submit of any kind, CPU-only tests on duck rail, single-variable contrasts, falsifier-gated joins, receipts for every claim.

Bottlenecks (from banked verdicts M1675/M1676/M1706/M944):
B1 pool 712k COCONUT not cut over (retrieval needs truth staged).
B2 learned fp transformer ensembles vs our deterministic bits (same name, different thing).
B3 forward-sim ICE/GL rerank of non-hit share (needs GPU/download).
B4 fitted GBM ranker + LIB_TAU (ranker-last per order).
B5 multi-spectrum agg median/max/s-max.
B6 candidate details ChEBI/LMSD + PubChem tiers + env pinning.
B7 S4 0B collapse + S1 backfire + dose law (gemma).
B8 blind 0 (retrieval-blind forced 0; only C-breaker converts).

Open questions: which single B moves pooled selmax +0.01 with no member regress >0.02 and fp not regressing (M1710 bar)? Which B is CPU-testable this week vs GPU-gated? What is the cheapest falsifier per B?
Axioms to kill: bigger model fixes retrieval; more sentences fix S4; train margin transfers to pooled fp (killed M1706); popularity equals correctness (killed A13).
Assumptions to expose: pool composition constant; tie-order artifacts; env parity; scorer semantics.

Ask (each external): give 3 ideas max, each with mechanism + cheapest falsifier + cost (CPU/GPU/operator-browser) + predicted delta vs bar. Cite research that addresses our bottlenecks (papers, not prose). No claim without a falsifier. Keep reply under 1500 words so the rail evidence stays small.


---

You are Duck-Luna on the external council. Persona: skeptical experimentalist. Other members: Haiku fast pruner, Gemini literature scout, Brave outside-data retriever, local consolidator. You are aware of each other; do not duplicate their angles.

Situation and bottlenecks: see council-brief.md (B1-B8, bars, axioms to kill). Registry pointers: M1675 gap accounting, M1706 pooled verdict, M944 doctrine, M935 no-submit.

Task: propose at most 3 ideas addressing B1-B8. Each idea: mechanism in 3 sentences, cheapest falsifier (single-variable, preregistered bar: pooled selmax +0.01, no member regress over 0.02, fp not regressing), cost class (CPU free / GPU billed / operator-browser), predicted delta. Cite at most 3 papers or prior receipts. No prose without a falsifier. Under 1500 words.

Then critic: list your own 3 ideas weakest points first (2 lines each). Next round you will see the other members replies and must steelman one rival idea and kill one. Loop continues till no open questions and no axioms remain. Round 2 you will choose a new unique expert persona different from all others.
