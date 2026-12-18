FORECAST + SATISFIED first line. Structured 1-4.

Context: TinyLM E64, 100,032 params. JS f64 replica 963 ms/step (polar 638+backprop 325). Stack: SIG positions, staggered homotopy (order 14,12,15,10,13,11,9,8,7,5,6,3,4,1,2,0), NorMuon polar. GH torch-f64 PARITY PASS (logits <=8e-14, grad <=1.6e-9, polar <=5.8e-16).
JS wave-1 @1500 stag+NorMuonCubic: T1 8+7 fresh20, T2 0, T3 10+10 fresh24. Banked JS SIG+Adam(.003) hr149: 27+26 fresh51.
GH wave 24 arms (own44/own55/fresh44/tern60/TF44, @1500 warm s9201 unless noted):
T1 id-adam(.001) 28,0,53,60,.066 | id-normon 13,0,27,34,.373 | sig-adam 0s | sig-normon 0s | stag-adam(.001) 0s | stag-normon 28,21,44,0,.172 | stag-fresh 0s | stag-qk 23,20,47,0,.142 | stag s9202 13,11,30 | stag-long3000 28,26,54,.058 | hom300 15,16,28 | hom1200 12,5,18
T2 sig-adam 0s, sig-normon 0s TF.50, stag-normon 0,0,1 TF.43, stag s9202 0s
T3 id-normon 20,0,27 | sig-adam 0s | sig-normon 0,1,0 | stag-fresh 0s | stag-normon 8,6,10,.63 | stag-long3000 23,22,44,.105 | stag s9202 17,13,29 | stag-qk 19,21,35
Stag arms: 0 @300-600, ignite @1000. Sig arms step0=0 static. Seed variance large.
T2 mechanism (JS): TF/token .8108=T1 control, TF-exact 0/60; col digits pos4/7/10 .067/.083/.117 (pos1 .983); greedy div pos4 55/60. Attention pos4: L1H1 correct tens .226/.234, L1H0 prevNL .995. Lens L0 7/60 vs L1 4/60.
Polar: blk0 qkv momentum rank exactly 13 (ln1 input=13 token embeddings; sigma12 .0346, sigma13 ~1e-8). Cubic polar singulars 13x1+51x0; trainer truncated SVD matches.

1. Attribution: single best factor for JS wave-1 < hr149 and GH T1 stag-normon (28/21) >> JS (8/7)? (optimizer vs lr .001/.003 vs exact-vs-40iter cubic polar vs dose/anneal vs stream/seed variance) Proving contrast? Falsifier arm?
2. T2 rank hypotheses (H0 NL-lock / no digit circuit past col1 / SIG wrong for trace / dose) + ONE discriminating training-side test + predictions.
3. Polar truncated vs completion: matters for learning? Exact 13-dim restricted polar sound/cheaper? Scope?
4. Registry: flag any number above NOT proven as stated. SATISFIED YES/NO + corrections.

SCRATCHPAD PROTOCOL: VERIFY first (100,032 decomposition; 638+325=963; rank-13 argument; .81^17 vs TF-exact 0 via per-position). Mark UNVERIFIED unchecked numbers.
