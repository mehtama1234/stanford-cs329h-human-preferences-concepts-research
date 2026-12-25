# Role Boundaries and Stop Signals Turn Base Predictors into Assistants

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Source:**
  - `raw-material/extracted/rlhfbook/04-instruction-tuning.md` (*RLHF Book, Chapter 4*, Nathan Lambert; 17,237 bytes; SHA-256 `5cdb8d020bd9...`; sections: *Instruction Training*, *Chat Templates and the Structure of Instructions*, *Loss Masking*).
- **Dominant Fundamental Limit:** `sample_support` (pretraining already instills broad world knowledge, so a small, cleanly formatted instruction-response dataset teaches the assistant role boundary and stopping behavior).

**Why does a small set of formatted conversations turn a raw text predictor into a helpful assistant when vast pretraining alone cannot?**

---

## 1. First-Principles Mechanism (RLHF Book Chapter 4 Synthesis)

A base pretrained language model is trained solely on next-piece continuation: given *"What is the capital of France?"*, it may simply continue with *"What is the capital of Germany? What is the capital of Italy?..."* (`04-instruction-tuning.md`). Supervised instruction training turns that raw text predictor into a conversational assistant via two structural mechanisms:

1. **Role-Delimited Chat Templates (`system`, `user`, `assistant`):**
   A template (`apply_chat_template`) serializes multi-turn dictionaries into flat sequences bounded by special control markers (e.g., `<|im_start|>system ... <|im_end|>`, `<|im_start|>user ... <|im_end|>`, `<|im_start|>assistant\n`). Appending `<|im_start|>assistant\n` cues generation, and training on `<|im_end|>` teaches the model when to stop speaking.
2. **Assistant-Only Loss Masking:**
   During multi-turn supervised training, cross-entropy loss is computed **only** on assistant response pieces, masking out `system` and `user` prompt pieces. Without masking, the model wastes gradient updates learning to imitate user questions rather than assistant answers.
3. **Foundation for Downstream Preference Training:**
   All downstream RLHF, direct preference alignment, and rejection-sampling stages reuse the exact same chat template as a shared protocol so preference pairs and rollouts remain on-format.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Unified text-to-text framing (T5, FLAN, T0) and small high-quality instruction datasets show that instruction training primarily surfaces and formats capabilities already latent in the pretrained weights rather than teaching vast new facts.
- **Industrial Lab Signal:** Frontier post-training pipelines (Tülu 3, OpenThoughts, Zephyr, Llama) standardize on strict chat templates, multi-turn assistant loss masking, and hierarchical system-prompt precedence.
- **Industry Production Reality:** A single mismatched control marker, trailing newline, or unmasked prompt bug between training and inference serving silently degrades instruction following and causes runaway generation past turn boundaries.
- **Gap Diagnosis:** Teams often treat instruction training as teaching facts rather than teaching a conversational interface; clean role boundaries, exact template parity, and assistant-only loss masking matter far more than raw training volume.

---

## 3. Observable Disproof Test

Train two identical base checkpoints on the same 50K multi-turn instruction dataset: one with assistant-only loss masking and exact chat-template parity at evaluation time, and one with unmasked loss (training on user prompts too) or a mismatched `<|im_end|>` marker at evaluation. If unmasked or template-mismatched training achieved equal instruction-following win-rate and stop-marker accuracy, the role-boundary explanation would be falsified.
