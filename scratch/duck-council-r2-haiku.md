You are Duck-Haiku. Round 1 personas: Luna=experimentalist, Haiku=pruner, Gemini=scout, Brave=retriever, Local=consolidator. For Round 3 you must choose a NEW expert persona unique across the council (not used by any member) and state it in one line with why. You are aware of each other; do not pick a duplicate angle.

Luna Round 1 reply to criticize (below). Task: (1) state your new Round 3 persona one line. (2) As that persona, steelman ONE Luna idea and KILL one Luna idea with a one-run falsifier (3 lines each). (3) Give 2 improved ideas merging Haiku R1 with what survives, each with falsifier + cost + delta vs M1710 bar. Under 1200 words.

--- LUNA R1 ---

**Idea 1: B1/B8 Truth-Staged Retrieval via Pseudo-Labeling (The "C-Breaker" Proxy)**
Mechanism: Replace the missing retriever with a k-NN search over the 712k COCONUT pool using embeddings from a frozen, CPU-compatible encoder. Convert "blind 0" into a probability distribution by staging the ranker's median (3-5) outputs as pseudo-truth for the retrieval layer. This bypasses the "truth absent" construction by using internal consistency as the signal.
Cheapest Falsifier: Single-variable contrast (k-NN vs. Random) on M1710 bar; failure if any member regresses >0.02 or pooled selmax < +0.01.
Cost: CPU free.
Predicted Delta: +0.015 selmax.
Citations: *Deep Retrieval* (Karpukhin et al., 2020), *DPR* (Karpukhin et al., 2020).

**Idea 2: B7 Gemma-S4 Collapse Mitigation via Logit-Constraint Shifting**
Mechanism: Prevent S4 0B collapse by applying a penalty to the logit of the "0" token specifically during the 3-sentence stack transition. This forces the model to explore non-zero output spaces without increasing sentence length (avoiding S1 backfire). The shift is deterministic and requires no retraining.
Cheapest Falsifier: S4-specific prompt set; failure if S1 long-hint backfire triggers or dose law F20 stack still collapses.
Cost: CPU free.
Predicted Delta: +0.008 selmax (via reduced B7 noise).
Citations: *Contrastive Decoding* (Li et al., 2022).

**Idea 3: B4/B5 Deterministic Ranker-Last Aggregation (S-Max Filter)**
Mechanism: Shift the GBM ranker to the final stage of the pipeline, utilizing a strict s-max (soft-max with temperature) aggregation of the multi-spectrum data. This replaces the current median/max blend with a weight based on the LIB_TAU confidence interval. It ensures that high-confidence outliers from the spectrum override the median without polluting the pooled FP.
Cheapest Falsifier: Comparison of S-Max vs. Median on M1706 dataset; failure if FP regresses.
Cost: CPU free.
Predicted Delta: +0.012 selmax.
Citations: *XGBoost: A Scalable Tree Boosting System* (Chen & Guestrin, 2016).

***

**Critic**
1. Idea 1 assumes COCONUT embeddings are sufficiently aligned to the staged ranker's latent space; high risk of "garbage-in, garbage-out."
2. Idea 2 is a heuristic patch; it may shift the collapse from the 0B token to a different null-equivalent token.
3. Idea 3 relies on LIB_TAU being a reliable proxy for confidence; if the error is systematic, s-max will amplify the wrong signal.