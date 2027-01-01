# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import subprocess, sys, os
def test_run():
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'run_replication.py'), '--seeds', '22101'], capture_output=True, text=True)
    assert r.returncode == 0 and '19 / 20' in r.stdout
if __name__ == '__main__':
    test_run(); print('replication kit ok')
