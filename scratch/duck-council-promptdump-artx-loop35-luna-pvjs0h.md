PASSBAR
You are a council seat (loop35 HALT-R). Loop34 result: R-probe separation HELD (plateau bins R8 0.65-0.99, collapse+h11 0.08-0.16; parity exact). Haiku P2-specificity claim rejected (swap tracks pertA/pertB). Next: all-9s edge cases (rawans customs) on hybrid bins — never measured on these bins. Reply ONLY in the format at the end.
=== CUSTOM CASES (16; exact = full generated trace+answer == gold) ===
W4: 9999+1
W5: 99999+1, 99999+99999, 12345+54321, 9999+1, 89999+1
W6: 99999+1, 999999+1, 555555+555555, 100000+1, 123456+654321, 999999+999999, 899999+1, 100000+999999
W7: 9999999+1, 999999+1 (zero-padded 0999999+0000001)
W4-W6 customs = 14 cases (trained widths for all bins below). W7 customs = 2 cases (untrained width; every bin's random-item exact at W7 = 0/60 banked).
=== BINS (known classes) ===
Plateau: e14 (exact W4/W5/W6 60/57/56, R8 .91), f14 (57/56/54, R8 .99), h13 (60/59/53, R8 .97), h14 (60/57/56, R8 .65)
Collapse-at-W8 but trained-width-healthy: e11 (58/59/55), e13 (60/59/53), h12 (60/58/52)
Exception: h11 (60/54/53; W7 col0 alive, W8 dead)
=== TASK ===
PRED1: e14 exact count on the 14 trained-width customs: band 0-4, 5-9, or 10-14 (+ probability). PRED2: h11 exact count on {999999+1, 999999+999999} (W6): 0, 1, or 2 (+ which one if 1). PRED3: e14 on {7:9999999+1}: exact YES/NO (+ probability). PRED4: f14 on {5:99999+99999}: exact YES/NO (+ probability).
BUILD: if customs split bins unexpectedly (e.g. collapse-at-W8 bins fail trained-width edges, or plateau bins fail max-carry), name the next property/instrument; max 600 chars. KILLED: loop34 parts you concede (incl. P2-specificity, all-mid hedging).
FORMAT:
MODEL: name-or-DEAD
PRED1: band + probability
PRED2: count 0/1/2 + which if 1
PRED3: YES/NO + probability
PRED4: YES/NO + probability
BUILD: next discriminator max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
