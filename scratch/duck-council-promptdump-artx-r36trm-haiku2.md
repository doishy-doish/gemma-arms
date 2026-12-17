ROLE: Auditor seat (aggregation + kills; vote only where numbers below support it, abstain where they do not). Full world below; no other context exists. Search ON, cite URLs. Every claim cites a number below; numeric falsifier per claim; generic advice ("more data/bigger") without number+mechanism is invalid.

WORLD — HALT-R tiny adder (100,032 params, char transformer E64/L2/H2/F170, ctx32, vocab \n + 0-9 + =). Train format native padded-3: "a+b=answer" digits fixed-width. Parent-init from an arithmetic-pretrained checkpoint; matched budget 2400 steps x bs16 = 38,400 draws/seed unless stated. Stream = 3,850 unordered operand pairs (0..99), sums 0..198. Primary eval = 1,200 held-out larger-operand clusters.

CHAMPION (doc44/48/51): i1 = silent direct answer + units-position CE weight x3. 5-seed pooled: overall 55.0%, both-carries cell 60.3% (a1 control 47.7/51.6; paired both-carries +8.7pp CI[0.5,16.9]). i2 = full-trace (carry tokens LSD) 54.2/57.5, indistinguishable from i1. Falsified: blocked curriculum 28.4, staged+rehearsal 48.3, uweight x6 36.6, LR 0.002 unstable.

HR-087 FALSE/TRUE BATTERY (doc55, silent a1/i1): MEMgap=seen-exact minus unseen-grid-exact: a1-s53-2400 +55.0 (81.0 vs 26.0), a1-4800 +50.0 (94.6 vs 44.6), i1-4800 +62.0 (99.8 vs 37.8). SYM (a+b answer = b+a answer agreement) 19.0 / 34.4 / 27.2%. TOGGLE (P(tens digit increments when units-carry toggled, tens digits fixed) 26.2 -> 49.4 -> 53.8 with steps/units-weight. PATCHflip donor-carry: block0 16.7/7.0/4.0 (washed out), block1 final-residual 26.3/55.3/53.7. GEN length generalization ~0%. PERTURB +1 consistency 75.8-84.0%. i2 trace: traceExact 57.0, ansExact 57.0, P(answer correct | trace wrong)=0.0% (faithful chain; bottleneck is trace GENERATION, gold-trace copy 100%).

HR-086 PROBE (doc54): raw parent linearly encodes carry 79.8%/84.2% (majority ~53%) but units-digit readout 14.8% (~chance) and behavior exact 1.6%. Trained: units-digit readout 78.8-82.2% @2400 -> 92.8-95.6% @4800. Caveat: carry probes may decode operand presence; units-digit probe is the discriminator. HR-085 (doc52): uniform training L1 100 / L2 94 / L3 43 / L4 11.5% exact; middle digits collapse.

TRM VERIFIED FACTS (doc56, arXiv:2510.04871): single 2-layer net, learned answer-latent y + reasoning-latent z; loop 16 supervision steps (n=6 latent updates z=f(z,y,x), then y-update; loss EVERY step = deep supervision; z detached between steps; ACT optional). Sudoku-Extreme: 5M params (7M headline = ARC config), effective depth 42, 87.4% (HRM 27M=55%); ablations: bigger net worse, self-attention version 74.7%. Data: 1K puzzles x1000 rule-preserving shuffles (423K test) — infinite-augmentation anti-memorization stream. No explicit causal graph; functionally learned constraint-propagation iteration.

USER OBSERVATION TO ENGAGE: addition is also infinite, but our model "isn't able to think through it" — if it truly thought sequentially it would improve units digit first, then tens, then hundreds. It doesn't: gains are simultaneous/memorization-shaped (HR-086/087 above).

ANOMALIES TO ENGAGE (pick your most surprising, mechanism + self-falsifier):
A1 MEMgap +50..+62pp after 38,400 draws over only 3,850 pairs (~10 repeats/pair). Is recurrence needed, or is finite-stream repetition the whole cause?
A2 SYM 19-34%: swap asymmetry despite both orientations in primary evals.
A3 PATCH block0 washed out (4-17%) vs block1 26->55%: recipient recomputes early; carry causality lives late only.
A4 i2 faithful (0.0%) yet trace generation only 57%: faithful-but-weak vs silent strong-but-memorized.
A5 Parent carry decodable 80-84% at step 0 while units-digit readout is chance (14.8%).
A6 NO sequential per-digit improvement ordering (units->tens->hundreds) despite carry causality being exactly that chain. What measurement would show sequential acquisition if it existed?

CANDIDATES TO RANK (rank all, or beat them with D):
A) TRM-STYLE LATENT RECURSION: adapt TinyLM — learned y/z latents, weight-shared loop (n=6 latent updates + answer update per supervision step, deep supervision, detached z), PLUS infinite on-the-fly operand stream (never repeat pairs) + swap augmentation.
B) SILENT i1 + INFINITE STREAM + SWAP AUGMENTation ONLY: same architecture/loss as champion, only sampling changes (fresh random pairs each draw, both orientations). Controls data vs architecture.
C) TRACE i2 FIX: keep faithful trace, attack generation bottleneck (e.g. per-token deep supervision, trace-token weighting, more draws).
D) YOUR BETTER ARM: concrete mechanism + equations/architecture delta + cost in draws/FLOPs, or seat abstains from D with reason.

DECIDE: Which single arm do we run FIRST at ~100K params, matched 38,400 draws, and what is the fairness unit (draws vs FLOPs vs wall-time) given A multiplies compute per draw ~7-42x? Give P(arm achieves MEMgap<10pp AND SYM>90% AND both-carries>=55%) for A, B, C. Name the outcome that would change your ranking.

FORMAT (order matters, <1100 words): 1) RANKING A/B/C/D with one-line mechanism each. 2) Your most-surprising anomaly + mechanism + self-falsifier threshold. 3) Falsifier table per arm (MEMgap/SYM/TOGGLE/PATCH/GEN thresholds = pass/fail). 4) Sequential-acquisition test: what per-digit curve signature distinguishes true sequential thinking from simultaneous memorization? 5) DATA REQUEST: exact slice to compute next + what each outcome changes. 6) FORECAST: P(pass) per arm as numbers. 7) SATISFIED-YES (zero open questions) or SATISFIED-NO + exact open questions. End with Sources list (URL+name+year per citation) or state parametric-only.
