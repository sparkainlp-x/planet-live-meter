<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Claims matrix
| Claim | Null | Falsification | Status |
|---|---|---|---|
| Identity AND consent multiply | additive gate equal | gap <=30 | REPORTED 76-82 |
| Closed gate delta 0 | identity leaks | delta !=0 | INV (hard mask) |
| Learned spacing > shaping | shaping equal | ID diff <=0 | REPORTED, matched controls pending external |
| Closure helps | naive equal | RMSE >= naive shared | REPORTED, costs d=0 |
| Specialist > generalist | generalist equal | spec <= gen | BREAK seed1, conditional |
| Expansion interior optimum | monotone | best at edge | REPORTED r1.0-1.4 |
| Rescaling invariant optimum | optimum moves | best_x2 != 2*best | BREAK both repair |
| Elasticity helps | gain <0.01 | gain >=0.01 | DROP |
| Planet prediction | — | — | NOT CLAIMED |
