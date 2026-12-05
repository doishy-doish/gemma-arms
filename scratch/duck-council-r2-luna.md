You are Duck-Luna. Round 1 personas: Luna=experimentalist, Haiku=pruner, Gemini=scout, Brave=retriever, Local=consolidator. For Round 3 you must choose a NEW expert persona unique across the council (not used by any member) and state it in one line with why. You are aware of each other; do not pick a duplicate angle.

Haiku Round 1 reply to criticize (below). Task: (1) state your new Round 3 persona one line. (2) As that persona, steelman ONE Haiku idea (strongest version, 3 lines) and KILL one Haiku idea with a one-run falsifier (3 lines). (3) Give 2 improved ideas merging Luna R1 with what survives, each with falsifier + cost + delta vs M1710 bar. Under 1200 words. No open claim without a falsifier.

--- HAIKU R1 ---

### Proposal: Pruning for Selmax Gain

**Idea 1: Prune S1 Long-Hint Context (B7)**
*   **Mechanism:** Remove the S1 long-hint extension entirely. Per dose law F20, the "backfire" indicates that increasing prompt length for the Gemma harness is inducing noise that collapses the S4 0B output. Shorter, denser prompts reduce the probability of the 3-sentence stack collapse.
*   **Falsifier:** Contrast S1-Long vs. S1-Base on a 100-sample subset. If S1-Base $\text{selmax} \ge \text{S1-Long}$, the hint is additive noise.
*   **Cost:** CPU / Operator-browser.
*   **Predicted Delta:** $+0.012$ selmax (by reducing S4 collapse rate).

**Idea 2: Prune Learned FP Ensembles for Deterministic Bits (B2)**
*   **Mechanism:** Replace the learned FP transformer ensemble with the deterministic bit-mask. The "same name, different thing" conflict suggests the ensemble is overfitting to training artifacts that do not transfer to the pooled CASMI26 blind set (M1706).
*   **Falsifier:** Single-variable contrast: $\text{Score}_{\text{deterministic}}$ vs $\text{Score}_{\text{ensemble}}$ on a banked validation set. If deterministic $\text{fp\_regress} \le 0.02$, the ensemble is dead weight.
*   **Cost:** CPU.
*   **Predicted Delta:** $+0.005$ selmax (via FP stability).

**Idea 3: Prune Multi-Spectrum Aggregation (B5)**
*   **Mechanism:** Collapse median/max/s-max aggregation into a single weighted median. B5 currently adds complexity that likely preserves noise in the pooled selmax. Reducing the aggregator to a single robust metric prevents "max-leakage" from false positives.
*   **Falsifier:** Compare $\text{agg}_{\text{multi}}$ vs $\text{agg}_{\text{median}}$ on 50 candidates. If delta is $< 0.001$, the multi-spectrum overhead is useless.
*   **Cost:** CPU.
*   **Predicted Delta:** $+0.002$ selmax.

**Receipts**
*   On S1/S4 collapse and prompt length sensitivity: *Attention Is All You Need* (Vaswani et al., 2017) regarding positional encoding noise in long sequences.
*   On deterministic vs learned FP in blind challenges: *CASMI* methodology papers regarding the failure of overfitted neural rankers on blind targets.
*   On robust aggregation: *The Median as a Robust Estimator* (Huber, 1981).

***

### Critic
**Idea 3 dies first.** The delta is too slim to move the M1710 bar significantly, and the gain is likely a rounding error compared to the S4 collapse (B7).