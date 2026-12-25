# Group-Relative Baselines and Verifiable Checks Cut Gradient Noise Without a Critic

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/06-policy-gradients.md` (121,442 bytes; SHA-256 `72b192d56174...`).
  - `raw-material/extracted/rlhfbook/07-reasoning.md` (35,330 bytes; SHA-256 `f9dd8691257d...`).
- **Dominant Fundamental Limit:** `incentive_or_proxy_gap` (critic estimation error and proxy reward drift versus exact verifiable outcomes and critic-free group baselines).

**Why does comparing a group of answers to the same prompt stabilize learning better than training a separate value judge?**

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

Applying reinforcement learning (RL) to language models (`06-policy-gradients.md`) treats each generated piece as an action and the full completion as a trajectory. Because sequence-level rewards arrive only at the end of hundreds or thousands of steps, credit assignment and variance reduction dominate algorithm design:

1. **PPO with a Learned Critic vs. Critic-Free Group Baselines (GRPO / RLOO):**
   - **PPO** trains a separate value network (critic) of the same size as the policy to estimate per-step advantages via GAE, doubling GPU memory and introducing critic warmup instability.
   - **GRPO (Group Relative Policy Optimization)** and **RLOO (REINFORCE Leave-One-Out)** sample a group of $G$ completions for the same prompt and normalize each completion's reward against the group mean and standard deviation:
     $$A_i = \frac{r_i - \text{mean}(\{r_1,\dots,r_G\})}{\text{std}(\{r_1,\dots,r_G\}) + \epsilon}$$
     This eliminates the critic network completely, halving memory while giving an unbiased, low-variance prompt-specific baseline.
2. **RL with Verifiable Rewards (RLVR) and Emergent Reasoning (`07-reasoning.md`):**
   When outcome rewards come from deterministic verifiers (math answer checkers, code unit tests) instead of learned preference models, the proxy gap shrinks dramatically. Models trained with GRPO or PPO on verifiable rewards spontaneously allocate longer chains of thought, self-verify, and backtrack—scaling test-time compute directly from outcome feedback.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Subtracting any action-independent baseline leaves the policy gradient unbiased while cutting variance; prompt-grouped baselines (RLOO/GRPO) exploit cheap parallel rollouts to replace fragile learned value functions.
- **Industrial Lab Signal:** Critic-free group-relative RL (GRPO/RLOO) paired with verifiable math/code checkers (RLVR, `07-reasoning.md`) has become the dominant recipe for reasoning models because it removes critic memory overhead and resists style-based reward hacking.
- **Industry Production Reality:** RLVR excels on verifiable domains (code, math, structured tool use), yet open-ended creative, safety, and conversational tasks still require preference or rubric judges where proxy hacking returns if KL anchors are removed.
- **Gap Diagnosis:** Critic-based PPO pays heavy memory and instability costs to estimate intermediate step values on sparse-reward text; group-relative baselines plus verifiable checks solve both memory and proxy-hacking limits wherever exact verification exists.

---

## 3. Observable Disproof Test

Compare policy-gradient variance and convergence on a multi-prompt verifiable task using (a) raw REINFORCE (no baseline), (b) prompt-grouped GRPO/RLOO baseline ($G=8$ rollouts/prompt), and (c) a biased critic baseline. If subtracting the prompt-group mean did *not* slash gradient variance dramatically compared to raw REINFORCE without needing a separate critic network, the group-baseline explanation would be falsified.
