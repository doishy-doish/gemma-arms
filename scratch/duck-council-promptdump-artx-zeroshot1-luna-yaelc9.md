PASSBAR
You are a council seat (zero-shot composition round). Premise only, no receipts, no results, and no hints from our side beyond this question:

A small local model has learned general math building blocks from short cases: digit addition, carry-in/carry-out, alignment on a tape or grid, and iterating one local step. It is now given long addition problems — much wider operands, long carry chains, and unequal operand lengths — with NO further training, examples, corrections, or information from our side. How can it solve long addition on its own? What must be true of what it learned for width, carry-chain length, and operand offset to cancel? What trends across width, carry-chain length, operand offset, and first-error position would show composition rather than memorization? What single observation would kill the claim that it composes freely?

=== OWNER-THINKING RULE (mandatory, HR926) ===
Before answering, think exactly like the owner:
1. ROTATION: name the variable that must cancel and the toy/coordinate where it cancels. No rotation named = you are grinding, say so.
2. TOY FIRST: start from a known object (ball/sheet, peer clock, Punnett 2x2, cylinder) and map to the hard case only after stating the known case.
3. NEIGHBOUR CHECK: who interferes with whom? Price mingling spoilage vs wall sacrifice vs jump-gate tau.
4. SICKNESS BEFORE SYMPTOM: name the upstream choice (input, diet, assumption) before any patch. Downstream patches without upstream cause = drift.
5. BREAK ONE ASSUMPTION: name one framing assumption whose removal rotates the problem, or state explicitly none found.
6. NO DRIFT: one decisive mechanism and one smallest test only. No spawning sub-checks without a decision branch.
=== TASK ===
Explain the mechanism by which long addition could be solved zero-shot from short-case building blocks, then give trend predictions and probabilities. Reply ONLY in the format at the end.
FORMAT:
MODEL: name-or-DEAD
ROTATION: variable that cancels, max 200 chars
TOY: known object first, max 200 chars
NEIGHBOUR: interference pricing, max 200 chars
SICKNESS: upstream choice, max 200 chars
ASSUMPTION: assumption to break or NONE-FOUND, max 200 chars
MECHANISM: how zero-shot long addition works if it works, max 600 chars
TRENDS: predicted exact/cell/first-error trends across width, carry-chain length, offset, max 600 chars
PFREE: probability exact stays high zero-shot as width/chain/offset grow, 0-100
PTICK: probability failure is mainly tick/rollout budget, 0-100
PCHAIN: probability failure is mainly per-step carry-relay reliability compounding, 0-100
PDELTA: probability failure is mainly operand-offset/alignment, 0-100
BUILD: smallest read-only decisive test, no training, max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: single observation that kills free composition, max 300 chars
739. COUNT739
PASSBAR
