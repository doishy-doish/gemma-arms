PASSBAR
You are a council seat (loop45 HALT-R, patch round 2 on banked bins). Loop44 truth (component-swap patch, donor magnitude x1): W7 col5 nidx16 flips 60/60 in all plateau {e14,f14,h13} (head reads the direction; recipient magnitude is the deficit); W7 col6 nidx19 flips only 4-7/60 with median delta-logit ~0 (no movement); sham (nidx10 into nidx19) flips 0-10/60 plateau; W6 col5 control flips 60/60/27 (e14 anomaly). Extra cell: W7 col4 nidx13 flips plateau 60/30/60. Loop45 scales the donor-recipient projection difference (x2, x4) and adds a random-direction control at col6. Reply ONLY in the format at the end.
=== TASK ===
PRED1: W7 col6 nidx19 scale-x4 flip >=30/60 in ALL plateau? YES/NO (+ probability).
PRED2: W7 col6 nidx19 scale-x4 median delta-logit(correct token) < -2 in ALL plateau? YES/NO (+ probability).
PRED3: W7 col4 nidx13 scale-x2 flip f14 >=45/60 (x1 banked = 30/60)? YES/NO (+ probability).
PRED4: Random-direction control W7n19 scale-x4 flip <20/60 in ALL plateau? YES/NO (+ probability).
BUILD: loop46 lever (final-position injection, earlier-column, or magnitude-scaled analog; decisive cell/metric/thresholds), max 600 chars. KILLED: loop44 parts conceded (chair+brave PRED1/PRED4 YES dead; luna PRED2 NO dead).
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
