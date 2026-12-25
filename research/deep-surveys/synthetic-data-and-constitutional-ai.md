# Grounded Teacher Transfer Scales Supervision While Unfiltered Self-Loops Collapse

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Source:**
  - `raw-material/extracted/rlhfbook/12-synthetic-data.md` (*RLHF Book, Chapter 12: Synthetic Data & Teacher Transfer*, Nathan Lambert; 50,019 bytes; SHA-256 `db12625ae9fb...`; sections: *The Roles of Synthetic Data*, *Teacher Transfer with Synthetic Data*, *Adapting Teacher-to-Student Transfer for LMs*).
- **Dominant Fundamental Limit:** `sample_support` (human annotation is too slow and expensive to cover 1M+ prompts or 10B-piece reasoning traces, so synthetic teachers, AI feedback, and structured filtering scale supervision—provided diversity and grounding prevent model collapse).

**Why does training a model on its own unfiltered outputs erase rare skills while grounded teacher-guided data keeps expanding them?**

---

## 1. First-Principles Mechanism (RLHF Book Chapter 12 Synthesis)

Early RLHF assumed humans were the only viable source of demonstrations and preference labels (`12-synthetic-data.md`). Once GPT-4-class models crossed human reliability on instruction following and rubric judging, post-training shifted to **synthetic data and teacher-to-student transfer**:

1. **Scale Jump (10M to 10B Word Pieces):**
   Datasets grew from Alpaca (52K prompts, ~10M pieces) to Tülu 3 (1M+ samples, ~500M pieces) and OpenThoughts 3 (~10B pieces of reasoning traces). Synthetic pipelines generate prompts, completions, preference pairs (UltraFeedback), and LLM-as-a-judge filters at a fraction of human cost.
2. **Offline vs. On-Policy Sequence Transfer:**
   Classic teacher-to-student transfer (Hinton) matches soft per-step teacher probabilities ($\mathcal{L}_{\text{WORD-KD}}$), while sequence-level transfer (Kim & Rush) trains the student on teacher-generated sequences $\hat{u}$. Modern reasoning models (Qwen3, DeepSeek, GLM-5) increasingly use **on-policy teacher transfer**, where the student generates rollouts and a stronger teacher (or verifier/constitution) scores or provides step-level feedback on the student's own distribution.
3. **Avoiding Model Collapse:**
   Repeatedly training on unfiltered, single-model self-generations narrows the tail of the distribution (**model collapse**). Mixing in real human seed data, using diverse teachers, deduplicating, and applying strict quality or verifier filters prevents collapse in practice.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Model-collapse theory shows iterative self-training without fresh external data or filtering erodes tail diversity, whereas theoretical and empirical follow-ups (Gerstgrasser et al., Feng et al.) prove that accumulating real plus filtered synthetic data avoids collapse.
- **Industrial Lab Signal:** Frontier labs train massive internal teacher models (e.g., Claude Opus, Gemini Ultra) to transfer skills into smaller serving models, and pair Constitutional AI or AI feedback with verifiable math and code checks.
- **Industry Production Reality:** Synthetic supervised data has largely replaced human writers for standard instruction following, yet human data remains a competitive moat at capability frontiers and for ground-truth evaluation benchmarks.
- **Gap Diagnosis:** Naive self-training ("model trains on its own raw outputs") amplifies errors and collapses diversity; synthetic data only scales capability when anchored by a stronger teacher, explicit constitutional principles, or external verifiers.

---

## 3. Observable Disproof Test

Run 5 iterative generations of supervised training on a language model: (a) on unfiltered, unverified samples from its own previous generation (pure self-loop), versus (b) accumulating filtered samples scored by a fixed external verifier or stronger teacher, measuring tail-entropy and pass@1 across generations. If the unfiltered self-loop maintained equal tail diversity and accuracy over 5 generations, the collapse/grounding explanation would be falsified.
