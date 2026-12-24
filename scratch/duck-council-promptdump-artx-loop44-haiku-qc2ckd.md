PASSBAR
You are a council seat (loop44 HALT-R, patch round on banked bins). Loop43 truth: cross-width centroid decoder, st2 nidx16 — train W7 test W6 = 59-60/60 on all bins (reverse near-perfect); train W6 test W7 plateau {e14,f14,h13} = 57/40/44, collapse {e11,e13} = 60/51. Verdict: the W7 digit-slot carry signal is in the SAME direction as W6, attenuated toward the boundary, not rotated. Loop44 tests causal readout with an eval-only patch (hybrid14, succab-gated): at a target digit-slot position, replace the recipient row's projection on the slot's centroid direction u with a donor item's projection (same bin/width, donor carryOut label opposite to recipient), then recompute the final head at that position. Flip = patched argmax token equals the donor carryOut token ('0'/'1'). Reply ONLY in the format at the end.
=== TASK ===
PRED1: W7 col6 nidx19 component-swap flip >=30/60 in ALL plateau {e14,f14,h13}? YES/NO (+ probability).
PRED2: W7 col5 nidx16 component-swap flip >=40/60 in ALL plateau? YES/NO (+ probability).
PRED3: Sham (wrong-slot: projection taken from nidx10 donor rows onto nidx19 target) flip <20/60 in ALL plateau? YES/NO (+ probability).
PRED4: Positive control W6 col5 nidx16 component-swap flip >=40/60 in ALL plateau? YES/NO (+ probability).
BUILD: loop45 lever after patch verdict (magnitude scaling, earlier-column injection, or final-position injection; decisive cell/metric/thresholds), max 600 chars. KILLED: loop43 parts conceded (chair+haiku PRED3 NO dead; REV<=FWD dead; rotation dead).
FORMAT:
MODEL: name-or-DEAD
PRED1: YES/NO + probability
PRED2: YES/NO + probability
PRED3: YES/NO + probability
PRED4: YES/NO + probability
BUILD: next instrument max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
