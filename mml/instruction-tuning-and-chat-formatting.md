# Why does a small chat-format stage turn a text-completer into an assistant?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** script, tag, mask, reply, stop

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does training only on assistant replies inside clear role tags turn a rambling text-completer into a helpful conversational partner?

A base model only knows how to continue whatever text comes next, so a question can make it invent more questions instead of answering. Wrapping turns in clear role tags gives the model a clean script, while a training mask forces it to learn only from the reply and the stop sign. This small stage works because the model already holds broad knowledge and only needs the conversation format.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Instruction Fine-Tuning (SFT) serializes conversations with strict Jinja chat templates (`system`, `user`, `assistant` special tokens) and masks cross-entropy loss so gradients only update on assistant reply tokens and the stop token.
2. **Why it helps:** Role delimiters remove ambiguity between user prompts and model answers, while assistant-only loss masking concentrates every gradient step on generating helpful completions and stopping on cue instead of imitating user questions.
3. **Why that matters:** It establishes a reliable conversational interface and shared token protocol required before any downstream preference or RLHF stage can run.
4. **Simple picture:** Teaching an actor who already knows the language how to read a play script where 'USER:' and 'ASSISTANT:' cue when to listen, when to speak, and when to exit.
5. **What would disprove it:** Fine-tune two identical base checkpoints on the same 50K multi-turn dataset—one with assistant-only loss masking and exact chat-template parity, and one with unmasked prompt loss or a mismatched stop token at eval; if unmasked/mismatched training matches win-rate and turn-stopping accuracy, the role-boundary explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A new customer-service agent who already speaks fluent English learning a two-column call script that marks customer lines in gray and agent lines in bold.
- **Where the analogy breaks:** A human agent can improvise if a bold tag is slightly misspelled, whereas an LLM tokenizer treats a single missing newline or wrong stop token as an out-of-distribution prompt.
- **Boundary / counterexample:** If the pretrained base model lacks domain knowledge (e.g., an unseen language or specialized math), a small formatting SFT stage cannot invent that knowledge from scratch.
- **Transfer puzzle:** A voice assistant is trained on call transcripts without marking who is the caller and who is the agent, so during live calls it occasionally finishes the caller's sentence or asks itself follow-up questions. *What two fixes from instruction tuning stop it from speaking as the caller?*
  - *Strong answer:* Prescribes explicit speaker role tags (script delimiters) plus loss masking on caller turns so the model only learns to predict agent replies and end-of-turn stops.
  - *Common misconception:* Claims collecting 10x more unlabeled transcripts will automatically teach turn-taking.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Instruction Fine-Tuning (IFT / SFT)** (teaching a pretrained text-completer to follow the assistant script), **Chat Template (`apply_chat_template`)** (the Jinja rulebook that wraps each role in exact start and stop tags), **Assistant-Only Loss Masking** (hiding user prompt tokens from the loss so the model only learns from assistant replies), **End-of-Turn Token (`<|im_end|>`)** (the explicit stop sign ending an assistant turn)
- **Source:** `research/deep-surveys/instruction-tuning-and-chat-formatting.md` (SHA-256: `1883269dd0ef56f6…`)
- **What proof does not establish:** Chapter 4 focuses on formatting and template mechanics rather than proving an exact universal SFT dataset size across all domains.
