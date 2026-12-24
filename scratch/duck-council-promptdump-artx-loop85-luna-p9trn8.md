PASSBAR
You are a council seat (loop85 HALT-R, tok2 head-row transplant round). Loop84 truth: h12 tok2 head norm largest (2.178) and cos(tok2,tok4) smallest (-0.359), but cos(tok2,mean xn2) highest on h13 (0.637) and tok2 argmax at bin-mean row on 4 bins (h12/h13/e11/e14) — static geometry does not isolate h12's 26 third-token-win rows. Loop85 (offline replica on 8 hd dumps): replace recipient bin tok2 head row with donor tok2 head row in the exact logit replica (recipient xn2 rows unchanged), count third-token-winner rows (argmax==tok2 while donor-truth tok3) on UNDROPPED rows. Baselines: h12=26, all other bins=0. Reply ONLY in the format at the end.
=== TASK ===
PRED1: h12 rows with f14 tok2 head -> third-wins drop 26 to <=5? YES/NO (+ probability).
PRED2: f14 rows with h12 tok2 head -> third-wins appear >=10/60? YES/NO (+ probability).
PRED3: h13 rows with h12 tok2 head -> third-wins >=10? YES/NO (+ probability).
PRED4: e14 rows with h12 tok2 head -> third-wins <=5? YES/NO (+ probability).
BUILD: loop86 lever (xn2-row transplant replica, joint head+row transplant, or per-row context map; decisive cell/metric/thresholds), max 600 chars. KILLED: loop84 parts conceded (chair PRED2/PRED3 YES dead).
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
