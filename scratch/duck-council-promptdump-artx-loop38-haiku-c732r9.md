PASSBAR
You are a council seat (loop38 HALT-R). Context: hybrid bins show trace-fall split at untrained W7 (plateau bins e14/f14/h13/h12 trace correctly then fail last column; collapse e11/e13/h14 fail trace template immediately). Next instrument: forwardAll actdump port — block-row activations (embed, block0-out, block1-out, final) at trace positions on random T5 items (W4-W7, 60/width), gold carry-out per column emitted. Offline metric: leave-one-out nearest-centroid carry-out accuracy from 64d rows (chance = majority rate). Reply ONLY in the format at the end.
=== TASK ===
PRED1: block1-out carry accuracy at W6 last column: plateau {e14,f14,h13} each >=55/60? collapse {e11,e13,h12} each <=50/60? State YES/NO per group (+ probability).
PRED2: block1-out carry accuracy at W7 last column: plateau {e14,f14,h13} >=50/60? collapse {e11,e13} <=45/60? State YES/NO per group (+ probability).
PRED3: embed-row carry accuracy at W6 last column <=45/60 on all 8 bins? YES/NO (+ probability).
BUILD: next instrument after actdump port; name decisive bin/width/stage/metric, max 600 chars. KILLED: loop37 parts conceded.
FORMAT:
MODEL: name-or-DEAD
PRED1: plateau call+p / collapse call+p
PRED2: plateau call+p / collapse call+p
PRED3: YES/NO + probability
BUILD: next instrument max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
