Start: FORECAST: ... / SATISFIED: YES-or-NO. VERIFY block per computed number or UNVERIFIED.

FULL DATA (all numbers exact, receipts banked):
- Joint ternFin means by budget: 0.163@9600 -> 0.5645@19200 -> 0.796@38400 -> 0.898@76800 (5-10 seeds each). Headline 4term ignitions: 3/10@19200, 3/10@38400, 5/5@76800 (seeds9201-05).
- Pure ternary @19200 (ternpure): tern333 ignitions 3/5, ternFin 0.495. Ternbin (80/20): tern333 0.436, ternFin 0.460. [Answers your R56 question: 0.436 = tern333 mean, 0.460 = ternFin mean — both correct, different metrics.] Jointshuf (shuffled binary labels): ternFin 0.433. All within noise of each other.
- Staged@38400 (19200 pure ternary -> 19200 pure four): phase1 ternFin (snapshot, valid) 0.66/0.96/0.86/0.03/0.00; final ternFin 0.000 all seeds (retention 0); headline four ignites 5/5 (mean 0.802).
- PCGrad jointpc @19200 x10 paired vs joint: mean paired ternFin diff -0.361 (8/10 negative). Implementation: per-step separate grads for sub-batches 3bin/5tern/8four, project conflicting grads (dot<0) in alternating order, sum, one Adam step. Luna falsifier (<+0.03) triggered.
- C4 dose counts: chainreplay binary retention @10% share: 5 seeds, ratio 0.43; @25%: 5 seeds, ratio 0.291. Ternary replay: @10% ratio 0.29 (fin) hr113 8 seeds@9600; @27% ratio 0.126 hr116 5 seeds@19200.
- BUG DISCLOSED: snapshot exact comparator was broken (0-by-construction) in hr116-122 trainers; snapshot finalAcc and all final evals unaffected. "Phase1 exact 0/15" claims withdrawn; phase1 finalAcc stands.
- GIQ_plain (5-cell mean, fresh-seed plain): ~0.086. Retention cell best = chainreplay binary 0.43. Other cells 0.

ROUND-3 RUNNING NOW: replay@38400 (phase1 19200 ternary -> phase2 63%four/27%tern/10%bin, fixed snapshot) x5; joint@153600 x5. Discounted predictions: ternary retention ratio <=0.30; joint ternFin >=0.92.

SATURATION ASK (protocol close condition): name any NEW improvement beyond everything above with discounted prediction (x0.15 effects) + falsifier, or state EXPLICIT NONE. Wall claims only as proved bounds. If explicit none from both seats + agent, loop closes.

End: open questions. URLs or no retrieval credit.
