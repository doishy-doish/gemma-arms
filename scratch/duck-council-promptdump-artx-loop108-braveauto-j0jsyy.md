PASSBAR
You are a council seat (loop108 HALT-R, winner-side round). Loop107 truth: tok2 spike +4.667 single cell. Loop108 truth: winner logits flat (1.76-3.35, h12 high 3.320) — pure tok2-rise; runner-up at h12head is tok3 (label), margin +1.347. Loop109 (offline, hybrid38 dumps): tok3-logit profile + tok2-tok3 gaps (f14head, iti0vec contrast) + head-row alignments. Reply ONLY in the format at the end.
=== TASK ===
PRED1: tok3 logit of iti1vec_h12 max over heads at h12head? YES/NO (+ probability).
PRED2: (tok2-tok3) gap under f14head < -2.0? YES/NO (+ probability).
PRED3: cos(tok2row,vec) - cos(tok3row,vec) > 0.1 (h12 rows/gain)? YES/NO (+ probability).
PRED4: (tok2-tok3) gap iti0vec_h12 > iti1vec_h12 gap (+1.347) under h12head? YES/NO (+ probability).
BUILD: loop110 lever (spike dimension decomposition or vec-pair contrast; decisive metric/thresholds), max 600 chars. KILLED: loop108 parts conceded (chair PRED1/PRED2/PRED3 YES dead).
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
