CAP 100,032
ROLE: IMPROVER. One board, our data. Tables>=40%. Verdicts LAST. VERIFY=board annex.
BOARD (shared facts — use, don't re-derive):
- Trainer base e15ad110, 100,032 params receipt-verified. Roll rule: suites PASSx2 + succab ndiff0. Lane trainer currently holds REJECTED flop candidate (restore e15ad110 pending go).
- Mul 2-digit: warm@1500 5/5 med58 popsd1.85; cold@1500 rate.8 med52; cold@4500 rate1.0; ignition ~1200 steps.
- Addition solved (wave2 n47 rate.79); W5 holds 229 cells>=35, W6 max43, W7 max28 (doc317, 395 cells).
- Subtraction closed @1500 both formats; opw3 rate0 @1500. Dose-bound claims only (@1500, modern recipe, fresh60).
- Dead-set {9220,9223,9227,9228}. Dead mul: loss .24@3000, fresh13; carry probe dead encodes neither p0/c1, decodes d0 better (R2 .224 vs -.114).
- Format V=13 (NL, op, digits, =), digits separate tokens, no separators. Params incl. per-block LN 2x64.
- Chance floor fresh60 exact-match ~0. Profile: polarSec 58% of optSec, ~41% of trainSec; arena lossless ~0 speed; cached-norm flop rejected (duck optstep).
- Open: GH cliprow spec doc336b; pair-token; per-digit retro; position carry probe; fork D1 audit->D4 pair-token->D3 cliprow->D2 reopen@30k.
TASK: improve our tiny model (100,032 params, 2-digit multiplication fresh60). Propose ONE concrete change (training/format/data/architecture within cap) most likely to raise fresh60 exact-match or cut steps-to-ignition (~1200 now).
Must give: change; predicted effect (rate/median/step shift); falsifier (observed result that kills it); cost (steps x seeds; GH ~37s/1500 steps). Cite >=2 board numbers. No generic advice; dose-bound claims carry dose+config+scope.
CAP 100,032 last-line
