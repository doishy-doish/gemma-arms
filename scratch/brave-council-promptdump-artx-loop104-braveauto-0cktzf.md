PASSBAR
You are a council seat (loop104 HALT-R, census round). Loop103 truth: donor share .982 on win rows; donor-alone argmax tok2 (h12). Loop104 truth: iti1 donor row tok2-argmax ONLY under h12 head (margin +1.347; tok3 elsewhere); iti0 tok2 on 7/8 bins (natural label). Anomaly = single vector (iti1 mlpout_h12) x single head (h12 tok2). Loop105 (offline, hybrid38 dumps): correct donor-vector x head cross matrix (16 vecs x 8 heads). Reply ONLY in the format at the end.
=== TASK ===
PRED1: argmax(iti1vec_h12, f14head) == tok3? YES/NO (+ probability).
PRED2: tok2margin(iti1vec_h12, h13head) < 0? YES/NO (+ probability).
PRED3: argmax(iti1vec_h13, h12head) == tok3? YES/NO (+ probability).
PRED4: tok2margin(iti1vec_h12) max over 8 heads at h12head? YES/NO (+ probability).
BUILD: loop106 lever (head-side locus audit, margin landscape, or iti1 mlp-forward origin; decisive metric/thresholds), max 600 chars. KILLED: loop104 parts conceded (none).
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
