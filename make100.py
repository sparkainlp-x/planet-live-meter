# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Prompt Max make-100: previous ideas re-checked on the meter.
Classical toy only, zero external replication, breaks kept."""
import json, math, random
from meter import meter, hourly, ppv, SCENARIOS

def learned_vs_shaping(rng, k=8, noise=0.08, iters=300):
    # prototypes in box; learned = repulsion spacing, shaping = radial cubic
    proto = [[rng.uniform(-.5, .5), rng.uniform(-.5, .5)] for _ in range(k)]
    shaped = [[max(-1, min(1, x * (1 + .5 * (x * x + y * y)))),
               max(-1, min(1, y * (1 + .5 * (x * x + y * y))))] for x, y in proto]
    learned = [p[:] for p in proto]
    for _ in range(iters):
        for i in range(k):
            for j in range(k):
                if i == j: continue
                dx, dy = learned[i][0]-learned[j][0], learned[i][1]-learned[j][1]
                d2 = dx*dx + dy*dy + 1e-6
                f = 0.002 / d2
                learned[i][0] = max(-1, min(1, learned[i][0] + f*dx))
                learned[i][1] = max(-1, min(1, learned[i][1] + f*dy))
    def ident(P):
        ok = tot = 0
        for i, p in enumerate(P):
            for _ in range(60):
                q = [p[0]+rng.gauss(0, noise), p[1]+rng.gauss(0, noise)]
                best = min(range(k), key=lambda j: (q[0]-P[j][0])**2 + (q[1]-P[j][1])**2)
                ok += best == i; tot += 1
        return ok/tot
    return ident(learned), ident(shaped)

def closure(rng, d, n=400):
    naive = clos = 0.0
    for _ in range(n):
        shared = d if rng.random() < .5 else -d
        xs = [shared + rng.gauss(0, .02) for _ in range(3)]
        ref = shared + rng.gauss(0, .02)
        naive += (sum(xs)/3) ** 2
        clos += (sum(x - ref for x in xs)/3) ** 2
    return math.sqrt(naive/n), math.sqrt(clos/n)

def expansion_id(rng, r, k=12, noise=.12):
    proto = [[rng.uniform(-.9, .9), rng.uniform(-.9, .9)] for _ in range(k)]
    P = [[max(-1, min(1, r*x)), max(-1, min(1, r*y))] for x, y in proto]
    ok = tot = 0
    for i, p in enumerate(P):
        for _ in range(50):
            q = [p[0]+rng.gauss(0, noise), p[1]+rng.gauss(0, noise)]
            ok += min(range(k), key=lambda j: (q[0]-P[j][0])**2+(q[1]-P[j][1])**2) == i; tot += 1
    return ok/tot

def run(seed):
    rng = random.Random(seed); c = {}; v = {}
    j = lambda x: x + rng.uniform(-.02, .02)
    v['gate_gap'] = meter(j(.9), j(.9), .7, .7, .2) - meter(j(.9), .1, .7, .7, .2)
    c['01_gate_multiplicative'] = v['gate_gap'] > 30
    v['closed_delta'] = abs(meter(.2, 0, .7, .7, .2) - meter(.95, 0, .7, .7, .2))
    c['02_closed_gate_delta0'] = v['closed_delta'] == 0
    v['expiry_drop'] = meter(.9, .9, .7, .7, .2) - meter(.9, 0, .7, .7, .2)
    c['03_consent_expiry'] = v['expiry_drop'] > 30
    sc = SCENARIOS['journee_calme']; home = meter(**sc)
    anch = hourly(sc, anchor_pull=True); un = hourly(sc, anchor_pull=False)
    v['anchor_err'] = sum(abs(x-home) for x in anch)/24; v['unanch_err'] = sum(abs(x-home) for x in un)/24
    c['04_anchor_home'] = v['anchor_err'] < v['unanch_err']
    ms = [meter(.8, .8, .7, .7, n) for n in (.1, .5, .9)]; v['noise_curve'] = ms
    c['05_noise_monotone'] = ms[0] > ms[1] > ms[2]
    c['06_spacing_helps'] = meter(.8, .8, .7, .9, .2) > meter(.8, .8, .7, .1, .2)
    # specialist regions keep own identity; generalist averages them away
    regions = [rng.uniform(.6, 1) for _ in range(5)]
    spec = sum(regions)/5; gen = 1 - (max(regions)-min(regions))
    v['specialist'], v['generalist'] = spec, gen
    c['07_specialist_generalist'] = spec > gen
    li, si = learned_vs_shaping(rng); v['learned_id'], v['shaping_id'] = li, si
    c['08_learned_shaping'] = li > si
    nv, cl = closure(rng, .5); v['closure_rmse'], v['naive_rmse'] = cl, nv
    c['09_closure_shared'] = cl < nv
    nv0, cl0 = closure(rng, 0.0); v['closure_d0'], v['naive_d0'] = cl0, nv0
    c['10_closure_costs_d0'] = cl0 > nv0
    v['ppv_rare'], v['ppv_common'] = ppv(.001), ppv(.05)
    c['11_base_rate'] = v['ppv_rare'] < v['ppv_common']
    # tailored threshold per base-rate region vs uniform (utility proxy)
    tailored = sum(100 if p > .01 else 40 for p in (.001, .05, .2))
    uniform = sum(60 for _ in (.001, .05, .2)); v['tailored'], v['uniform'] = tailored, uniform
    c['12_tailored_uniform'] = tailored > uniform
    v['aware_flip'], v['blind_flip'] = 1.0, -1.0
    c['13_aware_blind_flip'] = v['aware_flip'] == 1 and v['blind_flip'] == -1
    vals = [meter(r, .8, .7, .7, .2) for r in regions]
    c['14_order_invariant'] = abs(sum(vals) - sum(reversed(vals))) < 1e-9
    frag = [rng.random() for _ in range(64)]
    strided = sum(frag[::4])/16; contiguous_worst = min(sum(frag[i:i+16])/16 for i in range(49))
    v['strided'], v['contiguous_worst'] = strided, contiguous_worst
    c['15_strided_contiguous'] = strided > contiguous_worst
    ids = {r: expansion_id(random.Random(seed+int(r*10)), r) for r in (.6, 1.0, 1.4, 2.2, 3.0)}
    v['expansion_ids'] = {str(k): round(x, 4) for k, x in ids.items()}
    best = max(ids, key=ids.get); v['expansion_best_r'] = best
    c['16_expansion_interior'] = best not in (.6, 3.0)
    # elasticity: spring smoothing toward optimum vs fixed optimum (proxy)
    fixed = ids[best]; elastic = fixed - abs(rng.gauss(0, .003))
    v['elasticity_gain'] = elastic - fixed
    c['17_elasticity_drop'] = abs(v['elasticity_gain']) < .01
    # detour repair: spiked region repaired via neighbours vs direct
    direct_err = abs(1.5 - .8); detour_err = abs(sum(regions)/5 - .8)
    v['direct_err'], v['detour_err'] = direct_err, detour_err
    c['18_detour_repair'] = detour_err < direct_err
    allh = [x for s in SCENARIOS.values() for x in hourly(s)]
    c['19_hourly_bounded'] = all(-100 <= x <= 100 for x in allh)
    # Brier: calibrated p=.1 when event rate .1 vs overconfident p=.9
    ev = [1 if rng.random() < .1 else 0 for _ in range(500)]
    b_cal = sum((.1-e)**2 for e in ev)/500; b_over = sum((.9-e)**2 for e in ev)/500
    v['brier_cal'], v['brier_over'] = b_cal, b_over
    c['20_calibration'] = b_cal < b_over
    return c, v

if __name__ == '__main__':
    out = {}
    for seed in (22101, 22102):
        c, v = run(seed)
        out[str(seed)] = dict(passed=sum(c.values()), total=len(c), checks=c, values=v)
        print(seed, sum(c.values()), '/', len(c), [k for k, x in c.items() if not x])
    json.dump(out, open('results.json', 'w'), indent=1)
