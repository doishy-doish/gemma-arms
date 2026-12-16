# R34-LANGTIER — Haiku (auditor; price the flexibility loss and bug surface)
Your job: audit the language-tier pitch — overhead claims, hand-backprop risk, single-purpose cost — against numbers; abstain honestly where spec is missing.

THE IDEA (user-proposed, "scaling to lower language"): rewrite the training loop in a low-level language — C (gcc/clang -O3 -march=native, OpenMP threads) or Rust — instead of Python-framework/TF.js dispatch. Claim: at tiny-model scale this is a first-order speedup and possibly the actual bottleneck, missed by framework-level (propulsion) analysis. Below C (assembly/intrinsics) explicitly out of scope.
NUMBERS (verified):
- Model: 100,032 params, ctx32, fixed shapes everywhere (vocab small, 2 layers, H=2, F=170 in eval cfg family). Fixed-shape = hand loop with zero dispatch, compiler auto-vectorization, no autograd graph.
- Current throughput: TF.js 38,400 target draws in ~3150s/cell = 12.2 draws/s (bs16, 2400 steps). 15-cell run ~1h wall ONLY via GH parallelism.
- PyTorch comparison point: starlab 103,055 params, full study (multiple seeds/configs, STaR loop) 15-18 min laptop. Framework dispatch at this scale is the dominant cost in most small-model stacks (per-op Python overhead >> 100K-param matmul time) — quantify or refute.
- Precedent: llm.c trains GPT-2 in pure C with OpenMP, competitive wall-clock vs PyTorch at small scale; micrograd/nanoGPT are the Python-gradient versions. GGUF/llama.cpp prove C/C++ inference speed at small models, but training (backward + optimizer state) is the hard part.
ANOMALIES YOU MUST ENGAGE:
L1 Framework-overhead dominance: at what model size does PyTorch dispatch stop mattering? Give the crossover with numbers; is 100K params deep in overhead-dominated territory on CPU?
L2 Hand-backprop risk: manual backward for attention/MLP/LN has silent-bug surface. Mitigation = gradient parity vs TF.js (our standing gate: <=1e-4, the 3.755e-6 precedent from trainer smokes). Is parity sufficient, or do optimizer-state bugs (Adam moments) hide from grad checks?
L3 C vs Rust vs C++ for numeric kernels: dev speed, SIMD control (intrinsics vs autovec), OpenMP vs threads, compile portability to GH runners + WASM. Pick one with numbers, not taste.
L4 Opportunity cost: C loop is single-purpose (one arch, fixed shapes). Every architecture experiment (Stage-1 full-trace changes shapes somewhat) costs C edits vs Python flexibility. Price the flexibility loss.
L5 Determinism/reproducibility bonus: fixed-shape C with fixed reduction order = bit-reproducible across runs/machines modulo FMA contraction. Worth anything for seeded science (our seed SD is 20.2pp — variance is the enemy)?

ANTI-GENERALIST RULES: R1 every claim cites a number above or searched source w/ URL+year. R2 every recommendation has numeric falsifier/threshold. R3 generic advice invalid. R4 mandatory data request (the measurement that decides it).
QUESTIONS:
Q1 Quantify L1: overhead-dominated regime boundaries (params x batch x device) with sources/arithmetic. Where do we sit?
Q2 Most-surprising anomaly (L1-L5 or own): mechanism + self-falsifier.
Q3 The falsifier experiment: exact C-loop milestone spec — what code, parity gate, throughput threshold (vs 12.2 draws/s TF.js baseline), compute budget (GH runner hours), kill criterion. Estimate dev hours honestly.
Q4 C vs Rust vs C++ verdict with numbers. GCC vs clang flag-level specifics if relevant.
Q5 Data request: the one benchmark/paper/measurement that most decides language-tier thesis.
Q6 FORECAST: P(C loop achieves >=10x TF.js draws/s at grad parity <=1e-4 within 2 dev-weeks) %. VERDICT: language-tier FIRST / after PyTorch port / NEVER for this project + first milestone.
Close: VERDICT, FORECAST, SATISFIED-YES/NO + open question. Under 1200 words. Search ON.
