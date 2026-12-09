#!/usr/bin/env python3
"""Lab 05: Instruction Tuning — Assistant-Only Loss Masking vs Unmasked Multi-Turn SFT."""
from __future__ import annotations


def simulate() -> dict:
    # Multi-turn conversation: system (40 tokens) + 2 user turns (60 + 80 tokens) + 2 assistant turns (100 + 120 tokens)
    system_tokens = 40
    user_tokens = 60 + 80
    assistant_tokens = 100 + 120
    stop_tokens = 2
    total_tokens = system_tokens + user_tokens + assistant_tokens

    # Unmasked SFT wastes gradient updates on system + user prompt tokens
    unmasked_assistant_share = assistant_tokens / total_tokens
    # Assistant-only loss masking focuses 100% of gradient signal on assistant replies + stop tokens
    masked_assistant_share = 1.0
    effective_signal_concentration_x = masked_assistant_share / unmasked_assistant_share

    assert unmasked_assistant_share < 0.6, "Unmasked SFT wastes >40% of gradient budget on prompt tokens"
    assert effective_signal_concentration_x > 1.6, "Assistant-only masking must concentrate >1.6x signal on replies"

    return {
        "lab_id": "lab05_sft_loss_masking_and_stop",
        "topic": "Instruction Fine-Tuning & Chat Templates",
        "fundamental_limit": "sample_support",
        "metrics": {
            "total_conversation_tokens": total_tokens,
            "assistant_tokens": assistant_tokens,
            "stop_tokens_supervised": stop_tokens,
            "unmasked_assistant_grad_pct": round(100.0 * unmasked_assistant_share, 1),
            "masked_assistant_grad_pct": round(100.0 * masked_assistant_share, 1),
            "signal_concentration_gain_x": round(effective_signal_concentration_x, 2),
        },
        "takeaway": (
            f"Without masking, {100.0 * (1 - unmasked_assistant_share):.1f}% of SFT token loss is spent imitating "
            f"system/user prompts; assistant-only masking concentrates {effective_signal_concentration_x:.2f}x more gradient on replies and stop tokens."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
