# Filtering Many Candidate Replies Concentrates Existing Skill Without RL Instability

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Source:**
  - `raw-material/extracted/rlhfbook/09-rejection-sampling.md` (*RLHF Book, Chapter 9: Rejection Sampling*, Nathan Lambert; 15,732 bytes; SHA-256 `a104b0d971f1...`; sections: *Training Process Step by Step*, *Generating Completions*, *Scoring Completions*, *Top Per Prompt vs. Top Overall*).
- **Dominant Fundamental Limit:** `sample_support` (sampling $N$ candidates from the current policy and filtering with a reward model or verifier concentrates probability mass on high-reward completions without running unstable policy-gradient updates).

**Why can drawing and filtering many replies match online reinforcement learning on supported tasks yet fail completely when base pass rates hit zero?**

---

## 1. First-Principles Mechanism (RLHF Book Chapter 9 Synthesis)

Online reinforcement learning (critic-based or group-relative) requires tuning critic networks, drift penalties, and clipping hyperparameters. **Rejection Sampling (RS)**—used in WebGPT, Anthropic HH, Llama 2 Chat, OpenAI PRMs, and formalized in RAFT/RSO (`09-rejection-sampling.md`)—achieves preference alignment using only supervised training:

1. **Sample-Score-Filter-Train Loop:**
   For $M$ prompts $x_1, \dots, x_M$, generate $N$ candidate completions $y_{i,j}$ from the current checkpoint, score every $(x_i, y_{i,j})$ with a reward model $\mathcal{R}$ (or verifier) to form the $M \times N$ reward matrix $R$, select the top completions (either $\arg\max_j r_{i,j}$ per prompt or top-$K$ overall pairs across $R_{\text{flat}}$), and run standard supervised training on the chosen completions.
2. **Why It Works (and Its Drift Cost):**
   Best-of-$N$ shifts the effective sampling distribution toward the tail of the base policy where high-reward answers already have nonzero probability. The expected distribution drift from the base policy grows predictably as $\text{drift} \approx \log N - \frac{N-1}{N}$, giving natural regularization without an explicit RL loop.
3. **Failure Mode When Coverage Is Zero:**
   Because RS only filters samples that the base policy can already produce in $N$ draws, if a prompt has $0\%$ pass rate under the current model, increasing $N$ cannot surface a correct answer—and naive reward maximization without deduplication or per-prompt caps can overfit to easy prompts.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Statistical Rejection Sampling Optimization (RSO) connects Best-of-$N$ filtering to the optimal drift-constrained RL policy $\pi^*(y|x) \propto \pi_{\text{ref}}(y|x)\exp(r(x,y)/\beta)$ when samples are weighted or filtered from $\pi_{\text{ref}}$.
- **Industrial Lab Signal:** Llama 2 Chat and modern reasoning pipelines run iterative rounds of Rejection Sampling supervised training (often paired with verifiable math/code checks) before or between RL stages to bootstrap strong policies stably.
- **Industry Production Reality:** Inference-time Best-of-$N$ trades $N\times$ serving compute for immediate quality gains, while training-time RS folds those gains back into 1-sample inference—provided prompt diversity and deduplication prevent mode collapse.
- **Gap Diagnosis:** Practitioners often overlook that RS is bounded by the starting policy's tail support: it amplifies existing good behaviors reliably, whereas online RL exploration is needed when base pass@$N$ is near zero.

---

## 3. Observable Disproof Test

Evaluate Best-of-$N$ ($N \in \{1, 4, 16, 64\}$) and Rejection Sampling supervised training on two prompt sets: (a) prompts where the base model has 15% pass@1, and (b) hard prompts where the base model has 0% pass@64. If RS supervised training improved pass@1 on the 0%-support prompts without external teacher data or exploration, the sample-support explanation would be falsified.
