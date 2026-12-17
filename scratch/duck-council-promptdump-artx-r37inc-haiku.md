ROLE: Auditor seat. Full world below; no other context exists. Search ON, cite URLs. Every claim cites a number below; numeric falsifier per claim; generic advice ("more data/bigger model") without number+mechanism is invalid. Recompute any number you derive; abstain where the brief cannot support a vote.

WORLD — HALT-R tiny adder: 100,032 params, char transformer E64/L2/H2/F170, ctx32, vocab \n + 0-9 + = (13 symbols; NO minus, times, divide, letters). Parent-init arithmetic lineage. ALL training so far: binary only, exactly ONE '+' per prompt, fixed operand slots, fixed answer width per regime. Never trained: two or more '+' in one prompt, variable term count, accumulator/running-total traces, subtraction/multiplication/division.

CURRENT FROZEN BINS (numbers banked):
- D-LSD@4800 (HR-089): fixed 2-digit a+b, units-first (LSD) emission. Exact 99.66/99.37, both-carries 100/98.94 (seeds 53/97); battery MEMgap +0.20/+0.15, SYM 99.6/99.2, TOGGLE 90.8/90.6, PATCH0 (block0 donor-carry transplant flips tens) 99.67/98.33, PATCH1 100/100, GEN (natural-format length) ~0. All 5 seeds >=92.7 exact at 4800 steps.
- VL-MSD@2400 (HR-090): pad4 prompt, width-5 answer, mixed operand lengths 1-4 in training. testAcc 88.91/87.71 (s53/s17), byMaxLen L4 85.1/83.0, perPlace all >=93.5, weakest cell 4x4 = 74.0/63.6, cell 2x2 = 91.2 (s53). Contrast HR-085 natural-format training: L4 exact 11.5%.
- VL-LSD (HR-090): tens place collapses to 13.8/12.2% @2400; @4800 s17 ignites (90.42, tens 93.87) but s53 stuck (19.32, tens 19.64).
- TRM-lite (HR-091): looped trunk Nsup=2/n=2 on VL format. testAcc 87.77/87.79 = VL-MSD within noise, 4x4 worse (64.4/54.4 vs 74.0/63.6), ~6x compute. Recurrence added nothing.
- Sequential-acquisition test (HR-088): FAIL all 10 runs — per-digit onsets H->T->U simultaneous/cliff, conditional gaps ~0pp, even under LSD emission where inference-time causality IS sequential in ignited seeds (PATCH0 91-100).

USER HYPOTHESIS TO JUDGE: the end goal is composition from simple true tools. Learn addition+carry once, grow it: larger operands, then practice sums with more terms (1+2+3= instead of 10+21=), later multiplication/division and more symbols, solving larger harder sums never seen. In-context version (user's "A"): examples in context show the SAME true addition rule with more terms; model frozen, no weight change; can it elicit the procedure and compose pairwise (running total) in the forward pass? Arbitrary rule-switching episodes (reversed output, carry discarded) were rejected by the user as teaching nothing true.

QUESTION: Can any CURRENT frozen bin above do this simple increment — unseen ternary sums (1+2+3= style, values/lengths varied) — purely from A-style support examples in context (e.g. "5+4+3=12\n2+7+1=10\n1+2+3=" fits ctx32), no retraining?

ANOMALIES TO ENGAGE (pick most surprising; mechanism + self-falsifier):
A1 GEN ~0 in natural format for every arm, yet VL-MSD solves lengths 1-4 inside its pad4 trained format: is "growth" just format-bound memorization of widths?
A2 VL 4x4 cell 63.6-74.0 while L1/L2 cells >=93.6: compounding per-digit error, capacity, or carry-chain length?
A3 Training acquisition is simultaneous (sequential test FAIL) yet ignited LSD inference is causally sequential (PATCH0 91-100): what carries over to a NEW composition (terms instead of digits)?
A4 VL-LSD tens collapse persists per-seed at 4800 (s53 19.32): iteration over digits is brittle — does that predict iteration over terms fails too?
A5 TRM recurrence gave exactly VL-MSD accuracy (87.77/87.79 vs 88.91/87.71): architecture was not the bottleneck anywhere yet — why would an accumulator loop be different?

FORMAT (order matters, <1100 words):
1) FORECAST FIRST: P(unseen ternary exact >=50% AND >=3x its no-support baseline) per frozen bin (D-LSD@4800, VL-MSD@2400, TRM-lite), separately for (a) direct continuation after support, (b) accumulator-trace support format shown in context. One line: P(1-shot subtraction elicitation, addition-only bin) if you judge it.
2) VERDICT MECHANISM: name the missing computational piece (accumulator state slot? parsing a second '+'? column-sum>9 carry magnitude? attention over variable slots?) — each claim cites a number above.
3) Most-surprising anomaly + mechanism + self-falsifier threshold.
4) CHEAPEST FALSIFIER: exact slice computable from EXISTING bins with NO training (prompt construction, n, baselines: no-support vs support vs shuffled/wrong-rule support; numeric pass/fail thresholds). DATA REQUEST: name it exactly + what each outcome changes.
5) If it fails: minimal episodic retrain design (variable term counts? accumulator trace?) with P(pass) and compute multiplier vs the 38,400-draw budget (2400 steps x bs16).
6) SATISFIED-YES (zero open questions) or SATISFIED-NO + exact open questions. End with Sources list (URL+name+year per citation) or state parametric-only.
