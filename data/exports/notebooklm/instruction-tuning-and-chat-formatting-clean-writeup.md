# Why does a small chat-format stage turn a text-completer into an assistant? — Clean Companion Writeup

> **Domain:** `stanford-cs329h-human-preferences-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does training only on assistant replies inside clear role tags turn a rambling text-completer into a helpful conversational partner?

A base model only knows how to continue whatever text comes next, so a question can make it invent more questions instead of answering. Wrapping turns in clear role tags gives the model a clean script, while a training mask forces it to learn only from the reply and the stop sign. This small stage works because the model already holds broad knowledge and only needs the conversation format.

## 2. 5-Rung Why-Ladder
1. **What changed:** Instruction Fine-Tuning (SFT) serializes conversations with strict Jinja chat templates (`system`, `user`, `assistant` special tokens) and masks cross-entropy loss so gradients only update on assistant reply tokens and the stop token.
2. **Why it helps:** Role delimiters remove ambiguity between user prompts and model answers, while assistant-only loss masking concentrates every gradient step on generating helpful completions and stopping on cue instead of imitating user questions.
3. **Why that matters:** It establishes a reliable conversational interface and shared token protocol required before any downstream preference or RLHF stage can run.
4. **Simple picture:** Teaching an actor who already knows the language how to read a play script where 'USER:' and 'ASSISTANT:' cue when to listen, when to speak, and when to exit.
5. **What would disprove it:** Fine-tune two identical base checkpoints on the same 50K multi-turn dataset—one with assistant-only loss masking and exact chat-template parity, and one with unmasked prompt loss or a mismatched stop token at eval; if unmasked/mismatched training matches win-rate and turn-stopping accuracy, the role-boundary explanation is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A new customer-service agent who already speaks fluent English learning a two-column call script that marks customer lines in gray and agent lines in bold.
- **Where it breaks:** A human agent can improvise if a bold tag is slightly misspelled, whereas an LLM tokenizer treats a single missing newline or wrong stop token as an out-of-distribution prompt.

## 4. Active-Recall Transfer Check
- **Scenario:** A voice assistant is trained on call transcripts without marking who is the caller and who is the agent, so during live calls it occasionally finishes the caller's sentence or asks itself follow-up questions.
- **Question:** *What two fixes from instruction tuning stop it from speaking as the caller?*
- **Strong answer:** Prescribes explicit speaker role tags (script delimiters) plus loss masking on caller turns so the model only learns to predict agent replies and end-of-turn stops.
- **Common misconception:** Claims collecting 10x more unlabeled transcripts will automatically teach turn-taking.
