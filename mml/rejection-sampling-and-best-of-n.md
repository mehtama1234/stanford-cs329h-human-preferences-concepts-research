# Why can sampling many tries and keeping the winner align a model without RL?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** tries, judge, winner, habit, ceiling

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does generating several candidate answers, scoring them, and fine-tuning only on the top picks align a model without unstable RL loops?

A model often already knows how to give a great answer, just not on its first try. By sampling several tries, letting a judge pick the winner, and training on those winners, the model turns its lucky best tries into its everyday habit. This simple trick hits a ceiling if the model never produces a good try in the first place.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Rejection Sampling (RS) generates N completions per prompt from the current policy, scores the M x N matrix with a reward model or verifier, filters to the top-per-prompt or top-K overall pairs, and runs standard SFT on the winners.
2. **Why it helps:** Best-of-N selection concentrates probability mass onto the high-reward tail of the starting policy while implicitly bounding KL drift to roughly log(N) - (N-1)/N, avoiding policy-gradient variance, critic networks, and clipping instability.
3. **Why that matters:** It lets teams align models (like Llama 2 Chat and WebGPT) using ordinary supervised fine-tuning whenever the base policy already has nonzero pass@N support.
4. **Simple picture:** Recording 10 takes of a pianist playing a piece, picking the cleanest take with a coach, and practicing only that clean recording so it becomes muscle memory.
5. **What would disprove it:** Evaluate Best-of-N (N=1..64) and RS-SFT on prompts with 15% base pass@1 versus hard prompts with 0% pass@64; if RS-SFT raises pass@1 on the 0%-support prompts without external teacher data, the sample-support explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An archer shooting 20 arrows, keeping only the 3 closest to the bullseye as reference form, and discarding the rest.
- **Where the analogy breaks:** Arrows never hit the target by pure hallucinated style, whereas a learned reward model judge can pick a verbose or sycophantic winner unless deduplicated and checked.
- **Boundary / counterexample:** When base pass@N is zero on hard reasoning problems, or when the reward judge rewards spurious length, filtering N samples cannot invent new solutions or stop reward hacking.
- **Transfer puzzle:** A code-generation team samples 32 candidate patches per bug report, runs unit tests to pick passing patches, and fine-tunes their model on the passing patches—seeing big gains on medium bugs but 0% gain on hard concurrency bugs. *Why did rejection sampling stall on the hard concurrency bugs, and what is missing?*
  - *Strong answer:* Identifies zero-support coverage (0 of 32 tries passed the unit tests on concurrency bugs) and recommends supplying external teacher demonstrations or online RL exploration.
  - *Common misconception:* Claims unit-test filtering is broken whenever pass@1 does not rise on hard bugs.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Rejection Sampling Fine-Tuning (RS / RAFT / RSO)** (sampling N tries, keeping the judge's winner, and running SFT to make it a habit), **Best-of-N KL Divergence (~ log N - (N-1)/N)** (the predictable drift away from the starting policy as you take more tries), **Top-Per-Prompt vs. Top-K Overall** (picking one winner for every prompt versus picking the highest-scoring winners globally), **Zero-Support Coverage Ceiling** (the hard limit when none of the N tries solves a prompt)
- **Source:** `research/deep-surveys/rejection-sampling-and-best-of-n.md` (SHA-256: `12ac44e666db4126…`)
- **What proof does not establish:** Chapter 9 notes that optimal prompt selection, deduplication, and sequencing between RS and RL remain empirical rather than settled by one universal formula.
