FORECAST + SATISFIED first line. Structured 1-4 below.

CONTEXT: TinyLM E64, 100,032 params (832 tok + 832 head + 64 ln_f + 2 blocks x (128 ln + 12,288 qkv + 4,096 out + 10,880 gate + 10,880 up + 10,880 down) — verify arithmetic). Exact f64 JS replica 963 ms/step batch16 (polar 638 + backprop 325). Stack: SIG positions via per-pair staggered homotopy (order 14,12,15,10,13,11,9,8,7,5,6,3,4,1,2,0) + NorMuon polar. GH torch-f64 port PARITY PASS vs JS fixture (logit diff <=8e-14, loss <=2.5e-14, grad scaled <=1.6e-9, polar diff <=5.8e-16). JS wave-1 (warm, stag+NorMuon cubic, @1500): T1 8/30+7/30 fresh20, T2 0 all, T3 10+10 fresh24. Banked JS SIG+Adam(lr.003) hr149 @1500: joint 27+26 fresh51.

GH WAVE (24 arms, torch f64, truncated-SVD polar; fields own44/30 own55/30 fresh44/60 tern60 TF44; all @1500 hom600 warm seed9201 unless noted):
T1 id-adam(.001): 28,0,53,60,.066 | T1 id-normon(.003): 13,0,27,34,.373 | T1 sig-adam: 0,0,0,0,1.72 | T1 sig-normon: 0,0,0,0,1.24 | T1 stag-adam: 0,0,0,0,1.51 | T1 stag-normon: 28,21,44,0,.172 | T1 stag-normon-fresh: 0s TF2.11 | T1 stag-normon-qk: 23,20,47,0,.142 | T1 stag-normon s9202: 13,11,30,0,.292 | T1 stag-normon-long3000: 28,26,54,0,.058 | T1 hom300: 15,16,28,0,.414 | T1 hom1200: 12,5,18,0,.508
T2 sig-adam: 0s | T2 sig-normon: 0s TF.500 | T2 stag-normon: 0,0,1,0,.434 | T2 stag-normon s9202: 0s TF.612
T3 id-normon: 20,0,27,0,.353 | T3 sig-adam: 0s | T3 sig-normon: 0,1,0,0,1.28 | T3 stag-normon-fresh: 0s | T3 stag-normon: 8,6,10,0,.631 | T3 stag-normon-long3000: 23,22,44,0,.105 | T3 stag-normon s9202: 17,13,29,0,.347 | T3 stag-normon-qk: 19,21,35,0,.244
Trajectories: stag arms collapse @300-600 (0) then ignite @1000 (T1 22/16); sig arms step0 snap 0 (static transplant), stag step0 27/0 (identity). Seed variance large (T1 stag 28/21 vs 13/11 by seed; T3 opposite direction).

T2 MECHANISM (JS replica): TF per-token acc .8108 (=T1 control .8167) yet TF-exact 0/60; column digits pos4/7/10 acc .067/.083/.117 (pos1 .983, carries/NL/final >=.85); greedy div pos4 55/60. Attention pos4: L1H1 correct tens pair .226/.234, L1H0 prevNL .995. Lens: digits L0 7/60 vs L1 4/60 at pos4. T1 control: both L1 heads attend correct MSD pair per position.
POLAR RANK: blk0 qkv momentum rank exactly 13 (ln1 input = 13 token embeddings; sigma12 .0346 sigma13 ~1e-8). JS cubic polar singular values 13x1+51x0; full SVD completes nullspace arbitrarily; trainer uses truncated SVD = JS object.

QUESTIONS:
1. ATTRIBUTION: single best factor for (a) JS wave-1 underperformance vs hr149, (b) GH stag-normon >> JS stag-normon on T1 (28/21 vs 8/7)? Candidates: optimizer algorithm, lr (.001 GH-adam vs .003), exact vs 40-iter cubic polar spectral filter, dose/anneal, stream/seed variance, eval sets. Name proving contrasts; falsifying arm?
2. T2: rank hypotheses (L1H0 NL-lock collision / no digit circuit beyond col1 / SIG positions wrong for trace tokens / dose) + ONE discriminating TRAINING-side next measurement with per-hypothesis predictions.
3. POLAR: truncated vs completion — matters for learning? Exact restricted polar in 13-dim token subspace sound/cheaper? Scope all blocks or blk0qkv only?
4. REGISTRY AUDIT: treat every number above as a claimed proven registry line. Flag any NOT proven as stated (missing condition/sample/n). SATISFIED: is this set exactly the proven set with no falsifier needed? YES/NO + corrections.

SCRATCHPAD PROTOCOL: VERIFY block first (param decomposition; 638+325=963; parity magnitudes; rank-13 argument; T2 0.81^17≈0.028 vs TF-exact 0 via per-position rates) before verdicts. Unverifiable: mark UNVERIFIED.
