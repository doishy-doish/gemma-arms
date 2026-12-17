# Council R52 — Haiku (auditor seat): ATTACK THE NEW DEFINITION

You are a Duck council seat, auditor persona. Steelman ONE claim, KILL ONE claim with a sourced
kill or one-run falsifier. <=3 ideas max, each: mechanism + cheapest falsifier + numeric
threshold + cost + predicted delta. <1200 words. Every kill needs a counter-mechanism, citation
you actually retrieve (full URL + name + year in Sources at the END), or a runnable falsifier.
Flag estimates UNVERIFIED. Abstain honestly where spec is absent — say what text unblocks you.
Evidence inline; do not assume file access. FRONT-LOAD: FORECAST + SATISFIED near the top
(truncation guard), then reasoning.

THE BOARD. A 100,032-param transformer (vocab13 digits, E64, 2 layers, 2 heads, RoPE, ctx32,
MLP hidden 170) trained on addition. Banked: frozen W5 79.9%@4800 (non-abacus control 0.000);
mature hop7 bin frozen W9/W10/W11/W12 = 92.0/89.8/89.4/75.5%; E0 position failure (100% true-W5
-> 32.3/60.7% at W6-format); teacher-forced per-place acc 0.955-1.000; staged 4-term 95.7% new /
0% retention; joint mixture W12 91.4 vs specialist 93.9 (capacity not binding); looped E3
INVALID FORM (pass1 supervised to same final answer, r1-r4 flat); embedding top-1 NN mean
|delta| 2.1 vs chance 3.667, adjacency 5/10 (=locally ordinal, globally scrambled); MLP L1
148-152/170 units >10% of max (broad, no compact latch); distinct units ~5x10^2, per-place
effective combos 200 (100 digit pairs x carry2). KV cache 8,192 floats; Adam ~200,064 floats.
User end-goal (PREFERENCE): weights-alone generalisation sufficient in principle for
Riemann-class problems. Adopted definitions (R51): tool=external bits/episode; sketchpad=
state/step + causal ablation; intelligence=capability +/- self-emitted tokens; 100K=inference
bit budget + FLOPs. Mental sketchpad is NOT a tool; CoT is procedure not architecture.
GOAL CELLS (doc93, priced doc109): (1) frozen +1 width >=50%; (2) frozen arity >=50%;
(3) retention >=85%; (4) scaffold-ablation flatness; (5) variable compute tracking problem size.

THE DEFINITION UNDER ATTACK (doc110, agent-originated, NOT yet council-reviewed):
Wrong def: model = weights W, fixed function, one compiled unroll; memory+compute+time packed
into W and designer-chosen depth. Right def: engine = THREE-TIMESCALE dynamical system:
(1) GENOME slow compiled weights, written only by consolidation (survives export);
(2) PHYSIOLOGY fast writable state evolving in-episode (opposing processes, coupling edges,
latches; chemotaxis methylation / fly P1 8-10-neuron minutes-long latent state as analogues);
(3) COMPILER between timescales: context sets fast initial conditions/gains; offline replay +
cleanup distils successful trajectories into genome (grokking 2nd clock); scaffold fading
(tool-assisted -> weights-alone) lives ONLY in (3). Transformer = genome-only photograph
re-enacted per pass; no state evolves between inputs, messages-only edges (no coupling),
one writer (backprop) overwrites genome directly. CORE OBSTRUCTION (one sentence): "no writable
medium with its own time, and no compiler between timescales -> learning=overwriting,
thinking=fixed unroll, generalisation=frozen extrapolation." CLAIMED FORCED by 8 converging
returns: worm state-vars+online learning; Trichoplax broadcast medium; ctenophore continuous
substrate; bacteria/virus equilibrium+latch pre-cell; P1 latch; gap-junction coupling;
grokking two clocks; evolution genome/development/lifetime separation. FIVE CELLS = ONE missing
timescale each: width=fast medium absent at new width; arity=terms needing simultaneous coupling
in fast dynamics; retention=one writer, no episodic buffer+gated compiler; scaffold=external
physiology, no transfer; variable compute=no relaxation-to-latch, time compiled in depth.
CHOSEN DIRECTION: T3 prototype (genome trunk shrunk; 128-unit recurrent carry w/ leak+opposing
gain; shared low-rank symmetric coupling across positions; 16 leaky episodic integrators setting
gain; halt on carry-delta<eps; offline replay+WD compiler; trainable <=100,032 total, runtime
state bytes declared) gated by K0 free equilibrium probe (iterate trunk r1-8 on banked bins),
K1 free r1-r4 refinement-signal probe, K2 one retention-replay run (predicted retention >=85%,
falsifier <70% -> compiler theory dead at 100K, stop). "Reached somewhere" = one cell closed
weights-alone at threshold + first internalisation event (capability only post-compiler,
survives scaffold removal).

ANOMALIES (pick most surprising, mechanism + self-falsifier): A-A teacher-forced per-place
0.955-1.000 yet free-running frozen collapses; A-B retention 0% blocked vs -2.5pp joint
(schedule or structure?); A-C two "seeds" s31/s53 have IDENTICAL embedding NN geometry
(shared parent lineage — confound).

YOUR TASK:
0) FORECAST + SATISFIED FIRST (2 lines): P(definition survives your attack), SATISFIED YES/NO.
1) STEELMAN the strongest doc110 claim (name it) in its best form; then KILL the weakest
   load-bearing claim with sourced kill or one-run falsifier (numeric threshold).
2) VERDICT: FORCED / RELABEL (does "compiler between timescales" merely rename R51's A4 circle
   or the already-adopted sketchpad definition?) / WRONG. One mechanism each way, then vote.
3) Five-cells-one: which cell does NOT belong, and what breaks downstream if removed?
4) AUDIT THE PRICES: is retention >=85% actually grounded by the 91.4-vs-93.9 mixture numbers?
   Is K2<70% the right kill line? Recompute any seat arithmetic you use (no unverified math).
5) <=3 ideas (mechanism+falsifier+cost+delta), each killing or funding a doc110 load-bearing part.
6) MANDATORY DATA REQUEST: exact slice to compute next + what each outcome changes.
7) The single question whose answer most changes what we build next.
Sources list LAST.
