# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import argparse, hashlib, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from make100 import run
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--seeds', nargs='+', type=int, default=[22101, 22102])
    p.add_argument('--expect-sha256', default=None); a = p.parse_args()
    if a.expect_sha256:
        h = hashlib.sha256(json.dumps(a.seeds).encode()).hexdigest()
        assert h == a.expect_sha256, f'seed hash mismatch {h}'
    for s in a.seeds:
        c, v = run(s); print(s, sum(c.values()), '/', len(c), [k for k, x in c.items() if not x])
