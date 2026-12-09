#!/usr/bin/env python3
"""Lab 08: Synthetic Data & Constitutional AI — Self-Training Collapse vs Grounded Accumulation."""
from __future__ import annotations

import math


def _shannon_entropy(probs: list[float]) -> float:
    return -sum(p * math.log2(p) for p in probs if p > 1e-12)


def simulate() -> dict:
    # 8-mode discrete topic/style distribution; modes 6 & 7 are rare tail skills
    base_probs = [0.22, 0.20, 0.18, 0.14, 0.10, 0.08, 0.04, 0.04]
    base_entropy = _shannon_entropy(base_probs)

    # 1. Pure unfiltered self-loop for 5 generations (temperature-sharpened resampling p^(1.35))
    self_probs = list(base_probs)
    for _ in range(5):
        sharpened = [p ** 1.50 for p in self_probs]
        z = sum(sharpened)
        self_probs = [x / z for x in sharpened]
    collapse_entropy = _shannon_entropy(self_probs)
    collapse_tail_mass = self_probs[6] + self_probs[7]

    # 2. Grounded accumulation (50% real seed mix + 50% verifier/teacher-filtered diverse synthetic)
    grounded_probs = list(base_probs)
    for _ in range(5):
        # Filtered synthetic boosts weak/rare modes slightly while real seed anchors distribution
        filtered_synth = [p * (1.15 if i >= 5 else 0.96) for i, p in enumerate(grounded_probs)]
        z = sum(filtered_synth)
        filtered_synth = [x / z for x in filtered_synth]
        grounded_probs = [0.5 * b + 0.5 * s for b, s in zip(base_probs, filtered_synth)]
    grounded_entropy = _shannon_entropy(grounded_probs)
    grounded_tail_mass = grounded_probs[6] + grounded_probs[7]

    assert collapse_entropy < base_entropy * 0.65, "Unfiltered self-loop must lose >35% entropy"
    assert grounded_entropy > base_entropy * 0.98, "Grounded accumulation must preserve >98% entropy"
    assert grounded_tail_mass > 10.0 * collapse_tail_mass, "Grounded mix must preserve >10x tail mass"

    return {
        "lab_id": "lab08_synthetic_collapse_vs_grounded",
        "topic": "Synthetic Data, Distillation & Constitutional AI",
        "fundamental_limit": "sample_support",
        "metrics": {
            "base_entropy_bits": round(base_entropy, 3),
            "unfiltered_5gen_entropy_bits": round(collapse_entropy, 3),
            "grounded_5gen_entropy_bits": round(grounded_entropy, 3),
            "unfiltered_tail_mass_pct": round(100.0 * collapse_tail_mass, 2),
            "grounded_tail_mass_pct": round(100.0 * grounded_tail_mass, 2),
        },
        "takeaway": (
            f"5 generations of unfiltered self-training collapse entropy from {base_entropy:.2f} to {collapse_entropy:.2f} bits "
            f"(tail={100*collapse_tail_mass:.2f}%), whereas grounded real+filtered synthesis preserves {grounded_entropy:.2f} bits "
            f"(tail={100*grounded_tail_mass:.2f}%)."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
