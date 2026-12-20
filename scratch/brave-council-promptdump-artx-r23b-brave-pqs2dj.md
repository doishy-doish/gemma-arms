CAP 100,032
ROLE: VERIFIER. Tables>=40%. Verdicts LAST. VERIFY=board annex.
BOARD (shared facts — use, don't re-derive):
- Trainer base e15ad110, 100,032 params receipt-verified. Roll rule: suites PASSx2 + succab ndiff0. Lane trainer currently holds REJECTED flop candidate (restore e15ad110 pending go).
- Mul 2-digit: warm@1500 5/5 med58 popsd1.85; cold@1500 rate.8 med52; cold@4500 rate1.0; ignition ~1200 steps.
- Addition solved (wave2 n47 rate.79); W5 holds 229 cells>=35, W6 max43, W7 max28 (doc317, 395 cells).
- Subtraction closed @1500 both formats; opw3 rate0 @1500. Dose-bound claims only (@1500, modern recipe, fresh60).
- Dead-set {9220,9223,9227,9228}. Dead mul: loss .24@3000, fresh13; carry probe dead encodes neither p0/c1, decodes d0 better (R2 .224 vs -.114).
- Format V=13 (NL, op, digits, =), digits separate tokens, no separators.
- Chance floor fresh60 exact-match ~0. Profile: polarSec 58% of optSec, ~41% of trainSec; arena lossless ~0 speed; cached-norm flop rejected (duck optstep).
- Open: GH cliprow spec doc336b; pair-token; per-digit retro; position carry probe; fork D1 audit->D4 pair-token->D3 cliprow->D2 reopen@30k.
Q0 IDENTITY: which AI/model are you operating as (the name your UI shows)? If not shown, reply 'unknown'.
Q1 RECOMPUTE: fbSec=10.2 polarSec=14.5 optSec=25.2 trainSec=35.4 (@1500). Polar as % of optSec? of trainSec? (optSec includes polarSec; 1dp, show arithmetic)
Q2 PARAMS: width64 F170 H2; per block qkv192x64 out64x64 mlp 3x(170x64); tok13x64 head13x64 lnf64. Total params? FFN total+%? Attention total?
Q3 RATES: mul warm@1500 / cold@1500 / cold@4500 (rate+median each). Rule: any closed-avenue claim carries dose+config+scope in same sentence.
Q4 LINEAGE: current trainer base? what sits on lanes now? roll rule?
Q5 VERIFY: name one board line you cannot check from Q1-Q4 numbers alone.
CAP 100,032 last-line
