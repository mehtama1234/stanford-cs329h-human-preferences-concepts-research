# stanford-cs329h-human-preferences-concepts-research — Why can sampling many tries and keeping the winner align a model without RL?

# Rejection Sampling & Best-of-N: Off-Policy Alignment Without RL Instability

- **Pinned Primary Source:**
  - `raw-material/extracted/rlhfbook/09-rejection-sampling.md` (*RLHF Book, Chapter 9: Rejection Sampling*, Nathan Lambert; 15,732 bytes; SHA-256 `a104b0d971f1...`; sections: *Training Process Step by Step*, *Generating Completions*, *Scoring Completions*, *Top Per Prompt vs. Top Overall*).
- **Dominant Fundamental Limit:** `sample_support` (sampling $N$ candidates from the current policy and filtering with a reward model or verifier concentrates probability mass on high-reward completions without running unstable policy-gradient updates).

---

## 1. First-Principles Mechanism (RLHF Book Chapter 9 Synthesis)

Online RL (PPO/GRPO) requires tuning critic networks, KL penalties, and clipping hyperparameters. **Rejection Sampling (RS)**—used in WebGPT, Anthropic HH, Llama 2 Chat, OpenAI PRMs, and formalized in RAFT/RSO (`09-rejection-sampling.md`)—achieves preference alignment using only supervised fine-tuning:

1. **Sample-Score-Filter-SFT Loop:**
   For $M$ prompts $x_1, \dots, x_M$, generate $N$ candidate completions $y_{i,j}$ from the current checkpoint, score every $(x_i, y_{i,j})$ with a reward model $\mathcal{R}$ (or verifier) to form the $M \times N$ reward matrix $R$, select the top completions (either $\arg\max_j r_{i,j}$ per prompt or top-$K$ overall pairs across $R_{\text{flat}}$), and run standard SFT on the chosen completions.
2. **Why It Works (and Its KL Cost):**
   Best-of-$N$ shifts the effective sampling distribution toward the tail of the base policy where high-reward answers already have nonzero probability. The expected KL divergence from the base policy grows predictably as $\text{KL} \approx \log N - \frac{N-1}{N}$, giving natural regularization without an explicit RL loop.
3. **Failure Mode When Coverage Is Zero:**
   Because RS only filters samples that the base policy can already produce in $N$ draws, if a prompt has $0\%$ pass rate under the current model, increasing $N$ cannot surface a correct answer—and naive reward maximization without deduplication or per-prompt caps can overfit to easy prompts.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Statistical Rejection Sampling Optimization (RSO) connects Best-of-$N$ filtering to the optimal KL-constrained RL policy $\pi^*(y|x) \propto \pi_{\text{ref}}(y|x)\exp(r(x,y)/\beta)$ when samples are weighted or filtered from $\pi_{\text{ref}}$.
- **Industrial Lab Signal:** Llama 2 Chat and modern reasoning pipelines run iterative rounds of Rejection Sampling SFT (often paired with verifiable math/code checks) before or between RL stages to bootstrap strong policies stably.
- **Industry Production Reality:** Inference-time Best-of-$N$ trades $N\times$ serving compute for immediate quality gains, while training-time RS distills those gains back into 1-sample inference—provided prompt diversity and deduplication prevent mode collapse.
- **Gap Diagnosis:** Practitioners often overlook that RS is bounded by the starting policy's tail support: it amplifies existing good behaviors reliably, whereas online RL exploration is needed when base pass@$N$ is near zero.

---

## 3. Observable Disproof Test

Evaluate Best-of-$N$ ($N \in \{1, 4, 16, 64\}$) and Rejection Sampling SFT on two prompt sets: (a) prompts where the base model has 15% pass@1, and (b) hard prompts where the base model has 0% pass@64. If RS SFT improved pass@1 on the 0%-support prompts without external teacher data or exploration, the sample-support explanation would be falsified.

---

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
