# R33-PIVOT — Haiku (auditor; audit the pivot's assumptions and costs)
Your job: audit every assumption in the pivot pitch (conserved tradeoffs, infra cost, opportunity cost) against numbers; abstain where the spec is missing and say what would unblock you.

THE PIVOT QUESTION: abandon incremental work on the current tiny model and instead BUILD OUR OWN from-scratch model aiming to be "best at everything, no weaknesses, fast"? User accepts multi-week/months exploration even if it fails (time-killing is acceptable), but wants kill criteria and an honest decomposition. CPU-only (GitHub free runners + browser), no GPU budget assumed.

WHERE WE ARE (verified numbers):
- Current model: 100,032-param char transformer, ctx32, parent-init, TF.js. Silent-direct addition (pair-disjoint, larger operand >=50): pooled 32.92% exact over 5 seeds (best seed 68.1%); HR-081 baseline was 0%. Scratchpad arm: 1.10% (diluted single-position loss ~2.3-2.6x).
- Compute reality: one TF.js cell = 2400 steps x bs16 = 38,400 target draws in ~3150s (~12 draws/s). 15-cell run ~1h wall on parallel GH runners. PyTorch answer-token-loss stacks are 10-50x faster in supervised tokens/s (starlab, below).
- Failure anatomy (R32 council, audited): weak seeds lose units digit (14.7%), strong seeds bottleneck tens (67.7%); sampler effect 0.07 SE pooled but 51pp digit-level shifts; seed SD 20.2pp.
- External existence proofs: starlab 103,055 params PyTorch from-scratch, STaR self-training loop, 58.2% vs 10.5% matched direct control, whole study 15-18 min on a laptop. TokenMix latent recurrence: 99.90% @49.5ms vs visible-token 99.9% @389.5ms (latency axis). ChainOfThought-Arithmetic 100,736 params: 3-digit split 100%, direct 8.33%.
ANOMALIES YOU MUST ENGAGE:
P1 "No weaknesses" vs conserved tradeoffs: every known axis (speed/accuracy/memory/data/generality) trades off. Define which weaknesses you claim can be eliminated vs merely moved, with a named mechanism per claim.
P2 starlab already occupies "tiny + fast + strong at arithmetic" — what would OUR build do that starlab's recipe + a PyTorch port of OUR model does not? If nothing, the pivot is a port, not a new model.
P3 Multi-task interference: "best at everything" implies multi-task. At ~100K params, capacity interference is documented (our own units/tens bottleneck is a within-task version). How many tasks can 100K-1M params hold before tasks cannibalize? Cite numbers/sources.
P4 Infra debt: building data engine + training loop + eval harness + STaR/verifier loop from scratch is most of the cost; model architecture is the cheap part. Estimate the split (weeks per component, CPU-only).
P5 Our TF.js stack's 10-50x supervised-throughput deficit is a PROPULSION problem (loss masking/port), fixable without a pivot. What does the pivot buy that Stage-1 (full-trace TF.js + fresh-init control, then PyTorch parity port) does not?

ANTI-GENERALIST RULES (violations = reply discarded):
R1 Every claim cites >=1 number above or a searched source with URL+year. No number, no claim.
R2 Every recommendation carries a falsifier/milestone with numeric threshold and a date-or-compute budget.
R3 Generic advice ("just scale data", "use a bigger model") without mechanism+number is invalid.
R4 Data request mandatory: name the measurement/citation that would decide pivot-vs-stay for you, and what each outcome changes.
QUESTIONS:
Q1 Decompose "best at everything, no weaknesses, fast" into measurable axes. Which weaknesses are eliminable, which are conserved?
Q2 Your most-surprising anomaly (P1-P5 or your own): mechanism + what proves you wrong.
Q3 Steelman the pivot in ONE concrete 2-milestone build plan (component, weeks, CPU cost, success threshold per milestone). Then kill criteria: what result at milestone 1 ends the pivot?
Q4 Opportunity cost: what does pivot delay/kill from the current path (Stage-1 full-trace + fresh-init + PyTorch parity port)?
Q5 Data request: the single measurement or paper that most decides this.
Q6 FORECAST: P(pivot path beats incremental path on user goals within ~3 months of CPU-only work) as % with interval. VERDICT: PIVOT / STAY / HYBRID (specify the hybrid split) + first milestone.
Close with VERDICT, FORECAST, SATISFIED-YES/NO + one open question. Under 1200 words. Search ON, cite sources.
