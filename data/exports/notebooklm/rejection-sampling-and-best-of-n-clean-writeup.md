# Why can sampling many tries and keeping the winner align a model without RL? — Clean Companion Writeup

> **Domain:** `stanford-cs329h-human-preferences-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does generating several candidate answers, scoring them, and fine-tuning only on the top picks align a model without unstable RL loops?

A model often already knows how to give a great answer, just not on its first try. By sampling several tries, letting a judge pick the winner, and training on those winners, the model turns its lucky best tries into its everyday habit. This simple trick hits a ceiling if the model never produces a good try in the first place.

## 2. 5-Rung Why-Ladder
1. **What changed:** Rejection Sampling (RS) generates N completions per prompt from the current policy, scores the M x N matrix with a reward model or verifier, filters to the top-per-prompt or top-K overall pairs, and runs standard SFT on the winners.
2. **Why it helps:** Best-of-N selection concentrates probability mass onto the high-reward tail of the starting policy while implicitly bounding KL drift to roughly log(N) - (N-1)/N, avoiding policy-gradient variance, critic networks, and clipping instability.
3. **Why that matters:** It lets teams align models (like Llama 2 Chat and WebGPT) using ordinary supervised fine-tuning whenever the base policy already has nonzero pass@N support.
4. **Simple picture:** Recording 10 takes of a pianist playing a piece, picking the cleanest take with a coach, and practicing only that clean recording so it becomes muscle memory.
5. **What would disprove it:** Evaluate Best-of-N (N=1..64) and RS-SFT on prompts with 15% base pass@1 versus hard prompts with 0% pass@64; if RS-SFT raises pass@1 on the 0%-support prompts without external teacher data, the sample-support explanation is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** An archer shooting 20 arrows, keeping only the 3 closest to the bullseye as reference form, and discarding the rest.
- **Where it breaks:** Arrows never hit the target by pure hallucinated style, whereas a learned reward model judge can pick a verbose or sycophantic winner unless deduplicated and checked.

## 4. Active-Recall Transfer Check
- **Scenario:** A code-generation team samples 32 candidate patches per bug report, runs unit tests to pick passing patches, and fine-tunes their model on the passing patches—seeing big gains on medium bugs but 0% gain on hard concurrency bugs.
- **Question:** *Why did rejection sampling stall on the hard concurrency bugs, and what is missing?*
- **Strong answer:** Identifies zero-support coverage (0 of 32 tries passed the unit tests on concurrency bugs) and recommends supplying external teacher demonstrations or online RL exploration.
- **Common misconception:** Claims unit-test filtering is broken whenever pass@1 does not rise on hard bugs.
