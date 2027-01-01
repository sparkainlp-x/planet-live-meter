# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from meter import meter, hourly, SCENARIOS
def test_gate():
    assert meter(.9,.9,.7,.7,.2) > meter(.9,0,.7,.7,.2) + 30
    assert meter(.2,0,.7,.7,.2) == meter(.95,0,.7,.7,.2)
def test_bounds():
    for s in SCENARIOS.values():
        assert all(-100 <= x <= 100 for x in hourly(s))
def test_noise():
    assert meter(.8,.8,.7,.7,.1) > meter(.8,.8,.7,.7,.9)
def test_scenarios_order():
    assert meter(**SCENARIOS['lumiere']) > meter(**SCENARIOS['journee_calme']) > meter(**SCENARIOS['sans_gate'])
def test_hourly_len():
    assert len(hourly(SCENARIOS['journee_calme'])) == 24
if __name__ == '__main__':
    for f in [test_gate,test_bounds,test_noise,test_scenarios_order,test_hourly_len]: f()
    print('5/5 ok')
