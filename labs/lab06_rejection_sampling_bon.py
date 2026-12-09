#!/usr/bin/env python3
"""Lab 06: Rejection Sampling & Best-of-N — Support Amplification vs Zero-Support Ceiling."""
from __future__ import annotations

import math


def simulate() -> dict:
    # Task A: base model has p = 0.15 pass@1; Task B: hard prompt has p = 0.0 pass@1
    p_supported = 0.15
    p_unsupported = 0.0
    n_values = [1, 4, 16, 64]

    pass_at_n_supported = {n: 1.0 - (1.0 - p_supported) ** n for n in n_values}
    pass_at_n_unsupported = {n: 1.0 - (1.0 - p_unsupported) ** n for n in n_values}
    # Analytical Best-of-N KL divergence: log(N) - (N - 1) / N
    kl_at_16 = math.log(16) - 15.0 / 16.0
    kl_at_64 = math.log(64) - 63.0 / 64.0

    assert pass_at_n_supported[16] > 0.90, "N=16 must lift 15% base pass@1 above 90% pass@16"
    assert pass_at_n_unsupported[64] == 0.0, "Zero-support tasks stay at 0% even at N=64"

    return {
        "lab_id": "lab06_rejection_sampling_bon",
        "topic": "Rejection Sampling & Best-of-N",
        "fundamental_limit": "sample_support",
        "metrics": {
            "base_pass_at_1": p_supported,
            "supported_pass_at_16": round(pass_at_n_supported[16], 3),
            "supported_pass_at_64": round(pass_at_n_supported[64], 4),
            "unsupported_pass_at_64": pass_at_n_unsupported[64],
            "bon_kl_n16_nats": round(kl_at_16, 3),
            "bon_kl_n64_nats": round(kl_at_64, 3),
        },
        "takeaway": (
            f"Best-of-16 lifts a {100*p_supported:.0f}%-supported task to {100*pass_at_n_supported[16]:.1f}% "
            f"at KL={kl_at_16:.2f} nats without RL instability, while 0%-support tasks remain at 0.0% even at N=64."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
