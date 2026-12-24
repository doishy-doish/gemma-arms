PASSBAR
You are a council seat (loop37 HALT-R). Loop36 offline results: failed-case trace agreement low everywhere (e14 .333, e13 .125, h11 .417); W7 leading-zero fePos split confirmed (e11/e13=1, h12=22, e14/f14/h13=25). Next measurement: 8 NEW custom cases (cust2) appended to the rawans list, run on the same 8 hybrid bins. New cases: {7,9999999,9999999} {7,1234567,7654321} {7,5000000,5000000} {7,1000000,1} {7,2222222,8888888} {7,8999999,1} {8,99999999,1} {8,12345678,87654321}. Exact = full generated trace+answer == gold. Random-item exact at W7/W8 = 0/60 on all bins (banked). Trained-width custom exact (loop35, of 14): h11 10, h12 11, h13 14, h14 1, f14 14, e11 8, e13 6, e14 13. Reply ONLY in the format at the end.
=== TASK ===
PRED1: {7,9999999,9999999} exact count over 8 bins: 0 / 1-4 / 5-8 (+ probability).
PRED2: {7,1000000,1} exact count over 8 bins: <=4 / >=5 (+ probability).
PRED3: {8,99999999,1} exact count over 8 bins: 0 or >=1; {8,12345678,87654321} exact count: 0 or >=1 (+ probability each).
PRED4: fePos (first-error char position) on {7,9999999,9999999}: group {e14,f14,h13,h12} all >=20? group {e11,e13,h14} all <=5? State each group YES/NO (+ probability).
BUILD: next discriminator after cust2 (forwardAll actdump port vs other); name decisive bin/case/metric, max 600 chars. KILLED: loop36 parts conceded.
FORMAT:
MODEL: name-or-DEAD
PRED1: band + probability
PRED2: band + probability
PRED3: first call+p / second call+p
PRED4: late-group call+p / early-group call+p
BUILD: next discriminator max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
