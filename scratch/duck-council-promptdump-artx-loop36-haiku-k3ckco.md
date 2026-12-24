PASSBAR
You are a council seat (loop36 HALT-R, offline round — no new runs). Loop35 all-9s customs measured on 8 hybrid bins (parity perfect). Trained14 exact counts: h11 10, h12 11, h13 14, h14 1, f14 14, e11 8, e13 6, e14 13. W7 customs exact 0 on all bins. On {7:9999999+1}, bins e14/f14/h13/h12 generated correct trace rows cols0-5 then failed at the last trace row (first-error pos 26); e11/e13/h14 failed from pos1 with a wrong trace template. +1 pure-chain cases (999999+1, 100000+1, 899999+1, 99999+1 at W6) failed on h11/e11/e13 while double-9s (999999+999999) passed on 7/8 bins. h14 passes only the zero-carry case (12345+54321). Reply ONLY in the format at the end.
=== METRIC (frozen) ===
Generated strings = trace rows (3 chars each) + final answer line. traceRowAgree(bin,case) = fraction of gold trace rows where the generated row at the same index is identical (missing row counts as disagree).
=== TASK ===
PRED1: mean traceRowAgree over FAILED trained14 cases only: e14 (1 fail), e13 (8 fails), h11 (4 fails) — for each: band >=.80 / .51-.79 / <=.50 (+ probability). (f14/h13: no trained14 fails, NA.)
PRED2: on {7:999999+1} (leading-zero W7 custom), first-error position: e11/e13: <=3 or >=14; h12: <=3 or >=14; e14/f14/h13: <=3 or >=14 (+ probability each).
PRED3: mean traceRowAgree across failed +1-chain cases (W6: 99999+1, 999999+1, 100000+1, 899999+1): band <=.34 / .35-.66 / >=.67 (+ probability).
BUILD: next discriminator — (a) new W7 custom family via eval-only case-list change, (b) forwardAll actdump port, or (c) other; name the decisive case/bin/metric, max 600 chars. KILLED: loop35 parts conceded (e.g. PRED2 first-call dead — the exact one was the double; band 0-4 dead).
FORMAT:
MODEL: name-or-DEAD
PRED1: e14 band+p / e13 band+p / h11 band+p
PRED2: e11e13 call+p / h12 call+p / e14f14h13 call+p
PRED3: band + probability
BUILD: next discriminator max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
