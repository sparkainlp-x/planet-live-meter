# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Planet Live Meter - classical toy scenario arithmetic only.
No real planet prediction. Identity AND consent multiply; anchor and
spacing add; noise subtracts. Hourly curve is a disclosed proxy."""
import math

def clamp(x, lo=-1.0, hi=1.0):
    return max(lo, min(hi, x))

def meter(identity, consent, anchor, spacing, noise):
    core = identity * consent
    return 100.0 * clamp(0.55 * (2 * core - 1) + 0.20 * (2 * anchor - 1)
                         + 0.15 * (2 * spacing - 1) - 0.35 * noise)

SCENARIOS = {
    "journee_calme": dict(identity=.8, consent=.8, anchor=.7, spacing=.7, noise=.2),
    "tempete_bruit": dict(identity=.6, consent=.6, anchor=.5, spacing=.5, noise=.9),
    "sans_gate": dict(identity=.8, consent=0.0, anchor=.7, spacing=.7, noise=.2),
    "lumiere": dict(identity=.95, consent=.95, anchor=.9, spacing=.9, noise=.1),
}

def hourly(scenario, hours=24, anchor_pull=True):
    """Noise follows day rhythm; anchor pulls meter toward home value."""
    home = meter(**scenario)
    out, cur = [], home
    for h in range(hours):
        s = dict(scenario)
        s["noise"] = max(0.0, min(1.0, scenario["noise"] + 0.25 * math.sin(2 * math.pi * (h - 6) / 24)))
        target = meter(**s)
        if anchor_pull:
            cur = cur + (0.25 + 0.5 * scenario["anchor"]) * (target - cur) + 0.15 * scenario["anchor"] * (home - cur)
        else:
            cur = target - 18.0 * math.sin(2 * math.pi * h / 24)  # unanchored drift proxy
        out.append(max(-100.0, min(100.0, cur)))
    return out

def ppv(prevalence, sens=0.9, spec=0.99):
    return sens * prevalence / (sens * prevalence + (1 - spec) * (1 - prevalence))
