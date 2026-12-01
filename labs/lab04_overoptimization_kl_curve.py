#!/usr/bin/env python3
"""Lab 04: Gao et al. Reward Over-Optimization Inverted-U Curve vs. KL Regularization Brake."""
from __future__ import annotations

import math


def simulate() -> dict:
    # Canonical over-optimization law as a function of KL distance d = sqrt(D_KL):
    # R_proxy(d) = alpha * d (climbs monotonically)
    # R_gold(d)  = d * (alpha - beta * log(1 + d)) (inverted-U: rises then crashes!)
    alpha = 1.0
    beta = 0.55

    ds = [0.25 * i for i in range(1, 61)]  # d in [0.25, 15.0]
    proxy_vals = [alpha * d for d in ds]
    gold_vals = [d * (alpha - beta * math.log(1.0 + d)) for d in ds]

    peak_idx = max(range(len(ds)), key=lambda i: gold_vals[i])
    d_peak = ds[peak_idx]
    gold_peak = gold_vals[peak_idx]
    proxy_at_peak = proxy_vals[peak_idx]

    # Unbounded optimization pushes to d = 15.0: proxy is huge, gold crashes deeply negative!
    d_unbounded = ds[-1]
    proxy_unbounded = proxy_vals[-1]
    gold_unbounded = gold_vals[-1]

    assert proxy_unbounded > 3.0 * proxy_at_peak
    assert gold_peak > 0.5 and gold_unbounded < -5.0

    return {
        "lab_id": "lab04_overoptimization_kl_curve",
        "topic": "Over-Optimization, KL Regularization, Synthetic Data & Post-Training Evaluation",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "optimal_kl_distance_d_peak": round(d_peak, 2),
            "proxy_at_peak": round(proxy_at_peak, 3),
            "gold_at_peak": round(gold_peak, 3),
            "unbounded_d": round(d_unbounded, 2),
            "proxy_at_unbounded": round(proxy_unbounded, 3),
            "gold_at_unbounded": round(gold_unbounded, 3),
        },
        "takeaway": (
            f"True gold utility peaks at KL distance d={d_peak:.2f} (gold={gold_peak:.2f}, "
            f"proxy={proxy_at_peak:.2f}); pushing unboundedly to d={d_unbounded:.1f} drives proxy "
            f"reward up to {proxy_unbounded:.1f} while crashing true gold utility to {gold_unbounded:.2f}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
