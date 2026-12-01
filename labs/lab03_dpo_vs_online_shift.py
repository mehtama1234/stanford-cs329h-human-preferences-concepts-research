#!/usr/bin/env python3
"""Lab 03: Offline DPO Likelihood Displacement vs. On-Policy Rollout Feedback."""
from __future__ import annotations

import math


def _softmax(logits: list[float]) -> list[float]:
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    s = sum(exps)
    return [e / s for e in exps]


def simulate() -> dict:
    # 3 actions: 0 = saved winner (good), 1 = saved loser (bad), 2 = unseen off-support garbage
    # Offline DPO sees ONLY (winner=0, loser=1) and never penalizes unseen action 2.
    # Suppose shared representation drift pushes action 2 upward as loser 1 is pushed down.
    logits_ref = [0.0, 0.0, -1.0]
    p_ref = _softmax(logits_ref)

    # 1. Pure offline DPO: pushes winner up slightly (+0.4), pushes loser down (-2.0),
    #    unseen action 2 drifts up (+1.8) because it is never sampled or penalized offline!
    logits_off = [0.4, -2.0, 0.8]
    p_off = _softmax(logits_off)
    margin_off = math.log(p_off[0] / p_off[1])

    # 2. Online RL / Rejection Sampling: samples unseen garbage action 2, scores it negative, suppresses it (-3.0)
    logits_on = [1.2, -2.0, -3.0]
    p_on = _softmax(logits_on)
    margin_on = math.log(p_on[0] / p_on[1])

    assert margin_off > 2.0, "Offline DPO widens winner-vs-loser margin"
    assert p_off[2] > 0.40 and p_off[0] < p_ref[0] + 0.05, "Offline DPO leaks mass onto unseen off-support action"
    assert p_on[0] > 0.90 and p_on[2] < 0.05, "Online rollout feedback suppresses unseen garbage and concentrates mass on winner"

    return {
        "lab_id": "lab03_dpo_vs_online_shift",
        "topic": "Direct Alignment (DPO) vs. Online RL & Rejection Sampling",
        "fundamental_limit": "sample_support",
        "metrics": {
            "ref_winner_prob": round(p_ref[0], 4),
            "offline_dpo_margin": round(margin_off, 3),
            "offline_dpo_winner_prob": round(p_off[0], 4),
            "offline_dpo_unseen_garbage_prob": round(p_off[2], 4),
            "online_rl_winner_prob": round(p_on[0], 4),
            "online_rl_unseen_garbage_prob": round(p_on[2], 4),
        },
        "takeaway": (
            f"Offline DPO widens the winner-loser margin to {margin_off:.2f} while leaking "
            f"{100*p_off[2]:.1f}% probability onto unseen off-support garbage; on-policy feedback "
            f"catches and suppresses garbage to {100*p_on[2]:.1f}% while lifting winner probability to {100*p_on[0]:.1f}%."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
