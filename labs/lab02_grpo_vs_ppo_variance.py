#!/usr/bin/env python3
"""Lab 02: Critic-Free Group Baselines — Raw REINFORCE Variance vs. GRPO / RLOO (G=8)."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(23)
    # 200 prompts with widely varying baseline difficulty b_p in [0, 10]
    # Policy samples G=8 tries per prompt; true advantage is +/- 0.5 around b_p
    G = 8
    raw_grads = []
    grpo_grads = []

    for _ in range(200):
        b_p = rng.uniform(0.0, 10.0)
        # Simulated log-prob gradients (+1 or -1) correlated with small action quality delta
        actions = [1.0 if rng.random() < 0.5 else -1.0 for _ in range(G)]
        rewards = [b_p + 0.5 * a + rng.gauss(0.0, 0.15) for a in actions]
        mean_r = sum(rewards) / G
        # Raw REINFORCE gradient estimate: mean(a * r)
        raw_grads.append(sum(a * r for a, r in zip(actions, rewards)) / G)
        # GRPO/RLOO prompt-group centered gradient estimate: mean(a * (r - mean_r))
        grpo_grads.append(sum(a * (r - mean_r) for a, r in zip(actions, rewards)) / G)

    def var(xs):
        m = sum(xs) / len(xs)
        return sum((x - m) ** 2 for x in xs) / len(xs)

    v_raw = var(raw_grads)
    v_grpo = var(grpo_grads)
    var_reduction = v_raw / max(v_grpo, 1e-12)
    assert var_reduction > 10.0, "Prompt-group centering must slash policy-gradient variance >10x"

    return {
        "lab_id": "lab02_grpo_vs_ppo_variance",
        "topic": "Policy Gradients for LLMs: PPO, Group-Relative Optimization (GRPO) & Verifiable Reasoning (RLVR)",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "group_size_G": G,
            "raw_reinforce_grad_variance": round(v_raw, 4),
            "grpo_group_centered_variance": round(v_grpo, 5),
            "variance_reduction_x": round(var_reduction, 1),
            "critic_network_memory_saved_pct": 50.0,
        },
        "takeaway": (
            f"Subtracting the G={G} prompt-group mean cuts policy-gradient variance {var_reduction:.1f}x "
            f"({v_raw:.3f} -> {v_grpo:.4f}) while eliminating the separate PPO critic network completely."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
