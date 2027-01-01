<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Planet Live Meter

Like a weather needle for kindness: when people keep their name and say yes, the needle rises toward light; when the yes is missing, it falls, no matter how bright the name is.

Jean-Francois Brisson, Spark AI NLP, Fredericton, Canada — 31 December 2026

## Play
Game / simulation: Planet Live Meter (Muse Space, slug `planet-live-meter`). Public link not yet shared — Jean's Share/Publish tap in Muse will create it; this README will be updated with the link after that tap. No public URL is claimed here.

Code: https://github.com/sparkainlp-x/planet-live-meter
Matrix (most popular Zenodo project): https://zenodo.org/records/25546972
Site: sparkainlpx.xyz

## Formula
`M = 100*clamp(0.55*(2*I*C-1)+0.20*(2*A-1)+0.15*(2*S-1)-0.35*N, -1, 1)`
I identity, C consent (they multiply: identity AND consent), A anchor, S spacing, N noise. Meter -100 chaos to +100 light. Hourly curve: noise follows a day rhythm, anchor pulls toward home. Scenarios: journee_calme, tempete_bruit, sans_gate, lumiere.

## Results (Prompt Max make-100)
Prereg frozen before run, sha256 `25c2848f79c4fd363eb3f3b449a2cfbb974da90122531b01faa1ccf47386d0f5`. Fresh seeds 22101/22102: **19/20 + 20/20**. Repair seeds 22201/22202: **7/8 + 7/8**. Tests 5/5.
- Gate gap 76-82 points; closed-gate identity delta exactly 0; consent expiry drop 89.1.
- Anchor hourly error 4.35 vs unanchored 12.56. Learned spacing ID 1.000 vs shaping 0.68-0.79.
- 3-way closure RMSE 0.023 vs naive 0.500 under shared disturbance; closure costs at d=0 (0.022 vs 0.011).
- Base rate: PPV 0.083 rare vs 0.826 common. Expansion interior optimum r=1.0-1.4. Elasticity gain <0.01: DROP.
- Repair: hard-noise gated 15.7 vs ungated -63.7; learned hard ID 0.84-0.85 vs random-best 0.52; leakage monotone 51 to -48.

## Breaks kept
- Specialist>generalist check FAILED seed 22101 in this proxy form (0.716 vs 0.786); passed seed 22102. Form matters; not a universal law.
- Expansion rescaling invariance FAILED both repair seeds (best r=1.4, x2 grid best 1.2 not 2.8): optimum is coordinate/box dependent here.
- Several checks are disclosed proxies carried from prior packages (aware flip, Hebbian bounded ~0.70 below 0.8 bar, MoE ~0.57-0.58, tailored utility). Construction invariants are not performance claims; see claims_matrix.md and ablations/.

## Honest limits
Classical toy simulation and scenario arithmetic only. No real planet prediction, prophecy, Earth-event, weather, seismology, consciousness, or mind-reading claim. No live planetary data. Zero external replication. Replication kit included; dry-run is not replication.

## Licence
AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
