VERIFY (restate in reply): delivered trainable params exactly 100032 (E=64 H=2 D=32 F=170 V=13, NPARAM pinned by suite test-counts); fresh60 = armSetBin(arm,4,60,seed2026) fixed n=60 items; loopK = K sequential passes over the same 2 blocks.

CONTEXT: tiny arithmetic LM. Mul arm M2+ema teacher: some seeds ignite (fresh60>=40), others stay dead (fresh<=13) despite train loss descending to ignited levels by 3000 steps (doc252 wrong-basin decoupling [receipt]). Halving lr rescued 2/4 dead seeds @1500. Trainer build 367c4089 (gates passed) adds: audit mode = per-unit mean|hid| by block/pass/set; --gradlog (grad-norm trace); --redo tau/every (Sokar ReDo dormant-unit recycling: reinit incoming, zero outgoing). Wave17 queued: audit ignited-vs-dead bins + dormant-fraction falsifier, gradlog falsifier, ReDo pilot on dead set. Fourth falsifier adopted from dump: ReDo on an ignited seed dropping fresh = falsifier before ReDo touches live seeds.

SEARCH BANKED (sidecar, titles/abstracts): PRH tests incl chess (2612.09309), Plato's Key stress (2612.12233); Rosetta-neuron populations DIVERGE with scale (2606.03990); attention-head stability across instances (2602.16740); ReDo verified (2302.12902).

QUESTIONS:
1. A (reasoning has own layers) mapped to passes: what statistic on per-pass activations distinguishes preserve/route (pass1) from reorganize (middle passes) from settle (pass4)? Is pass-as-depth sound at K=4, or does weight-sharing void the analogy?
2. B split: PRH capacity hypothesis (scale->convergence) vs circuit universality (specificity->resemblance, but populations diverge with scale). Our falsifiable read: CKA(ignited,ignited) > CKA(dead,dead) on fresh60 activations. Sound? What outcome kills each hypothesis separately? Complete ignorance note: audit v1 outputs pooled mean|hid| only; true CKA needs per-item activation dump (audit v2, not built).
3. Missing mechanisms/instruments for node specialization at 100k params (every unit employed, not uniform)? Rank top 3 next builds/tests with falsifiers.
4. SATISFIED with the position list? YES/NO + exactly what is missing.

Keep reply structured by question number. Do not invent numbers; use only numbers given above.
