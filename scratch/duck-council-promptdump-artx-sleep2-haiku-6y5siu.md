PASSBAR
You are a council seat (sleep2 HALT-R, owner-thinking round). Receipts: 4,558-param 1D NCA (S12,H64,1-hot, width-independent weights, pre-aligned strips per cell). JS Arm A (bidirectional, seed12345): exact 1.000 cell 1.000 W4-W1000, (9,9,1) 0/151 err, W2000 fresh-seed 10/10. JS Arm B causal-only from scratch (same recipe): FAILED unstable, (9,9,1) 151/151. Autopsy on Arm A: zeroing right-neighbour at eval changes nothing (exact 1.000) — bidirectional looks like a training scaffold, stored rule is causal. C port (float32, GitHub, 18k iters): full BPTT seed12345 PERFECT (70.1s, ~15x JS); seed777 full FAILED (stuck loss 1.95) while truncated-BPTT (detach18) was PERFECT (firstPerfect iter3000, 58.1s). Trunc seed12345 also perfect (53.4s, ratio 0.75 vs full; <=0.65 time bet DEAD, time-to-perfect collapsed). Parity gate (skipped before first C fire, remediated after): succession PASS bitwise; cross-lane bitwise initially FAIL (identical binary diverges AMD-vs-Intel runner pools via libm dispatch); FIXED by pinned ISA + GLIBC_TUNABLES baseline hwcap workflow — cross-lane bitwise PASS both arms, trunc perfect both lanes. Gate BANKED PASS (HR930); tunables workflow is the lane standard. Caveat: Intel-under-tunables runner not yet sampled (both gate runners AMD, different generations, agreed bitwise). Caveats: pre-aligned strips given; JS sparse/batched forwards bit-identical to lean (lossless). Reply ONLY in the format at the end.
=== OWNER-THINKING RULE (mandatory, HR926) ===
Before ranking, think exactly like the owner:
1. ROTATION: name the variable that must cancel (Archimedes r; here W) and the toy/coordinate where it cancels. No rotation named = you are grinding, say so.
2. TOY FIRST: start from a known object (ball/sheet, peer clock, Punnett 2x2, cylinder) and map to the hard case only after stating the known case.
3. NEIGHBOUR CHECK: who interferes with whom? Price mingling spoilage vs wall sacrifice vs jump-gate tau.
4. SICKNESS BEFORE SYMPTOM: name the upstream choice (input, diet, assumption) before any patch. Downstream patches without upstream cause = drift.
5. BREAK ONE ASSUMPTION: name one framing assumption whose removal rotates the problem, or state explicitly none found.
6. NO DRIFT: one ranked next action only. No spawning sub-checks without a decision branch.
=== TASK ===
Rank the next branches; give probability each gives a decisive (pass-or-kill) result:
B1: Multi-seed C replication of trunc arm (seeds 31337/55555/424242/2024 + existing 12345/777 = 6 seeds; full arm as control). Branch: trunc perfect >=5/6 with full showing lottery failures = truncated BPTT is the recipe; trunc failures too = scaffold story dead, back to recipe search.
B2: Causal-from-scratch retries in C (Arm B recipe, --causal, seeds 12345+777, full+trunc arms). Branch: any perfect = JS Arm B failure was seed/fluke, causal training viable; all fail like JS = bidirectional scaffold is load-bearing to TRAIN (not to run).
B3: Unaligned flat-string routing build (no pre-aligned strips; model must find digit alignment itself, BossFightA design in scratch; falsifier exact W7 0/60 vs control >50/60, pass >=36/60). Branch: pass = alignment routing learnable on the tape; falsifier = alignment is the sickness, routing stage needed before NCA.
B4: Sample-pool replay next in C (--flags variant: replay hard examples, dump Tax B item 2). Branch: iters-to-perfect < trunc at equal eval = real compute win; no gain = forward+eval dominates, stop optimizing training loop.
FORMAT:
MODEL: name-or-DEAD
ROTATION: variable that cancels, max 200 chars
TOY: known object first, max 200 chars
NEIGHBOUR: interference pricing, max 200 chars
SICKNESS: upstream choice, max 200 chars
ASSUMPTION: assumption to break or NONE-FOUND, max 200 chars
RANK: e.g. B1>B2>B3>B4
PB1: probability decisive 0-100
PB2: probability decisive 0-100
PB3: probability decisive 0-100
PB4: probability decisive 0-100
BUILD: top-rank branch executable unit, max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
