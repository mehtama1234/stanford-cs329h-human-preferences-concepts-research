#!/usr/bin/env python3
"""Lab 01: Bradley-Terry Reward Modeling Under Annotator Noise & Length Confounding."""
from __future__ import annotations

import math
import random


def _sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, x))))


def simulate() -> dict:
    # Fit 2-feature Bradley-Terry reward model r(y) = w_acc * accuracy + w_len * length
    # on 600 pairwise comparisons where raters have 20% flip noise AND a +1.2 length bias
    rng = random.Random(11)
    pairs = []
    for _ in range(600):
        a = (rng.uniform(0.0, 1.0), rng.uniform(0.0, 1.0))  # (true_acc, verbosity)
        b = (rng.uniform(0.0, 1.0), rng.uniform(0.0, 1.0))
        # Noisy human preference leans toward verbosity + accuracy
        score_a = 1.0 * a[0] + 1.4 * a[1]
        score_b = 1.0 * b[0] + 1.4 * b[1]
        p_a = _sigmoid(2.0 * (score_a - score_b))
        a_wins = rng.random() < p_a
        if rng.random() < 0.20:  # 20% annotator disagreement noise
            a_wins = not a_wins
        pairs.append((a, b) if a_wins else (b, a))

    w_acc, w_len = 0.0, 0.0
    lr = 0.05
    for _ in range(120):
        ga, gl = 0.0, 0.0
        for w, l in pairs:
            diff = w_acc * (w[0] - l[0]) + w_len * (w[1] - l[1])
            err = 1.0 - _sigmoid(diff)
            ga += err * (w[0] - l[0])
            gl += err * (w[1] - l[1])
        w_acc += lr * ga / len(pairs)
        w_len += lr * gl / len(pairs)

    # Compare learned reward on: concise-correct (acc=0.95, len=0.15) vs verbose-wrong (acc=0.25, len=0.95)
    r_concise_correct = w_acc * 0.95 + w_len * 0.15
    r_verbose_wrong = w_acc * 0.25 + w_len * 0.95

    assert r_verbose_wrong > r_concise_correct, "Length-confounded Bradley-Terry judge must misrank verbose-wrong above concise-correct"

    return {
        "lab_id": "lab01_bradley_terry_noise",
        "topic": "Bradley-Terry Reward Modeling, Annotator Disagreement & Preference Data Quality",
        "fundamental_limit": "sample_support",
        "metrics": {
            "learned_accuracy_weight": round(w_acc, 4),
            "learned_length_weight": round(w_len, 4),
            "reward_concise_correct": round(r_concise_correct, 4),
            "reward_verbose_wrong": round(r_verbose_wrong, 4),
            "misranking_margin": round(r_verbose_wrong - r_concise_correct, 4),
        },
        "takeaway": (
            f"Trained on length-biased, 20%-noisy human votes, the Bradley-Terry judge learns a "
            f"larger weight on verbosity ({w_len:.2f}) than accuracy ({w_acc:.2f}), scoring a "
            f"verbose-wrong answer ({r_verbose_wrong:.2f}) above a concise-correct one ({r_concise_correct:.2f})."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
