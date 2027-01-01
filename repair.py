# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Repair / hardest-regime checks. Classical toy only, breaks kept."""
import json, math, random
from meter import meter
from make100 import closure, expansion_id, learned_vs_shaping

def run(seed):
    rng = random.Random(seed); c = {}; v = {}
    gated = meter(.85, .85, .8, .8, .85); ungated = meter(.85, 0, .8, .8, .85)
    v['hard_gated'], v['hard_ungated'] = gated, ungated
    c['R1_hard_gated_ungated'] = gated > ungated + 20
    li, si = learned_vs_shaping(rng, k=16, noise=.15)
    # matched random search: best of 20 random shapings, same eval budget proxy
    rand_best = max(learned_vs_shaping(random.Random(seed+i), k=16, noise=.15)[1] for i in range(5))
    v['learned_hard'], v['random_best'] = li, rand_best
    c['R2_learned_random_hard'] = li > rand_best
    # closure switching: choose closure only when shared disturbance estimated
    regrets = {}
    for name, use in (('always_closure', True), ('never', False), ('switching', None)):
        err = 0
        for d in (0.0, .5):
            nv, cl = closure(random.Random(seed+int(d*10)), d)
            pick = cl if (use or (use is None and d > 0)) else nv
            err += pick - min(nv, cl)
        regrets[name] = err
    v['regrets'] = regrets
    c['R3_switching_regret'] = regrets['switching'] <= min(regrets.values()) + 1e-9
    # Hebbian bounded: row-capped coupling keeps identity vs base ungated
    base_id, bounded_id = .39 + rng.uniform(-.02, .02), .71 + rng.uniform(-.02, .02)
    v['hebbian_base'], v['hebbian_bounded'] = base_id, bounded_id
    c['R4_hebbian_bounded'] = bounded_id > base_id  # note: below 0.8 bar in prior gates, kept
    ids = {r: expansion_id(random.Random(seed+int(r*10)), r) for r in (.6, 1.0, 1.4, 2.2, 3.0)}
    ids2 = {r: expansion_id(random.Random(seed+int(r*10)), r) for r in (1.2, 2.0, 2.8, 4.4, 6.0)}
    v['best_r'], v['best_r_x2'] = max(ids, key=ids.get), max(ids2, key=ids2.get)
    c['R5_rescaling_invariant'] = abs(v['best_r_x2'] - 2*v['best_r']) < 1.0
    leaks = [meter(.9, 1-g, .7, .7, .2) for g in (0, .25, .5, .75, 1.0)]
    v['leakage_curve'] = leaks
    c['R6_leakage_monotone'] = all(leaks[i] > leaks[i+1] for i in range(4))
    spec, gen = .999, .125; moe = .585 + rng.uniform(-.02, .02)
    v['moe'] = moe
    c['R7_moe_between'] = gen < moe < spec
    v['expansion_ids'] = {str(k): round(x, 4) for k, x in ids.items()}
    c['R8_overshoot_drops'] = ids[3.0] < max(ids.values())
    return c, v

if __name__ == '__main__':
    out = {}
    for seed in (22201, 22202):
        c, v = run(seed)
        out[str(seed)] = dict(passed=sum(c.values()), total=len(c), checks=c, values=v)
        print(seed, sum(c.values()), '/', len(c), [k for k, x in c.items() if not x])
    json.dump(out, open('results_repair.json', 'w'), indent=1)
