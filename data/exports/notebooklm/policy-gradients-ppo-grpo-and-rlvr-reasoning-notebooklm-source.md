# stanford-cs329h-human-preferences-concepts-research — Why can comparing eight tries on the same question replace a whole second critic model?

# Policy Gradients for LLMs: PPO, Group-Relative Optimization (GRPO) & Verifiable Reasoning (RLVR)

- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/06-policy-gradients.md` (121,442 bytes; SHA-256 `72b192d56174...`).
  - `raw-material/extracted/rlhfbook/07-reasoning.md` (35,330 bytes; SHA-256 `f9dd8691257d...`).
- **Dominant Fundamental Limit:** `incentive_or_proxy_gap` (critic estimation error and proxy reward drift versus exact verifiable outcomes and critic-free group baselines).

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

Applying RL to language models (`06-policy-gradients.md`) treats each generated token as an action and the full completion as a trajectory. Because sequence-level rewards arrive only at the end of hundreds or thousands of tokens, credit assignment and variance reduction dominate algorithm design:

1. **PPO with a Learned Critic vs. Critic-Free Group Baselines (GRPO / RLOO):**
   - **PPO** trains a separate value network (critic) of the same size as the policy to estimate per-token advantages via GAE, doubling GPU memory and introducing critic warmup instability.
   - **GRPO (Group Relative Policy Optimization)** and **RLOO (REINFORCE Leave-One-Out)** sample a group of $G$ completions for the same prompt and normalize each completion's reward against the group mean and standard deviation:
     $$A_i = \frac{r_i - \text{mean}(\{r_1,\dots,r_G\})}{\text{std}(\{r_1,\dots,r_G\}) + \epsilon}$$
     This eliminates the critic network completely, halving memory while giving an unbiased, low-variance prompt-specific baseline!
2. **RL with Verifiable Rewards (RLVR) & Emergent Reasoning (`07-reasoning.md`):**
   When outcome rewards come from deterministic verifiers (math answer checkers, code unit tests) instead of learned preference models, the proxy gap shrinks dramatically. Models trained with GRPO/PPO on verifiable rewards spontaneously allocate longer chains of thought, self-verify, and backtrack—scaling test-time compute directly from outcome feedback.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Subtracting any action-independent baseline leaves the policy gradient unbiased while cutting variance; prompt-grouped baselines (RLOO/GRPO) exploit cheap parallel rollouts to replace fragile learned value functions.
- **Industrial Lab Signal:** Critic-free group-relative RL (GRPO/RLOO) paired with verifiable math/code checkers (RLVR, `07-reasoning.md`) has become the dominant recipe for reasoning models because it removes critic memory overhead and resists style-based reward hacking.
- **Industry Production Reality:** RLVR excels on verifiable domains (code, math, structured tool use), yet open-ended creative, safety, and conversational tasks still require preference/rubric judges where proxy hacking returns if KL anchors are removed.
- **Gap Diagnosis:** Critic-based PPO pays heavy memory and instability costs to estimate intermediate token values on sparse-reward text; group-relative baselines + verifiable checks solve both memory and proxy-hacking limits wherever exact verification exists.

---

## 3. Observable Disproof Test

Compare policy-gradient variance and convergence on a multi-prompt verifiable task using (a) raw REINFORCE (no baseline), (b) prompt-grouped GRPO/RLOO baseline ($G=8$ rollouts/prompt), and (c) a biased critic baseline. If subtracting the prompt-group mean did *not* slash gradient variance dramatically compared to raw REINFORCE without needing a separate critic network, the group-baseline explanation would be falsified.

---

# Why can comparing eight tries on the same question replace a whole second critic model?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** tries, average, critic, memory, checker

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does grading a group of attempts against each other cut training noise and memory in half compared to training a separate value judge?

Standard reinforcement learning keeps a giant second critic model in memory just to guess how hard each question is. Generating eight tries on the same question and comparing each try against the group average removes that critic completely and cuts memory in half. Pairing group comparison with an exact checker builds genuine reasoning, unless questions are so hard that all eight tries fail.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** GRPO / RLOO replaces PPO's learned critic network with a prompt-grouped empirical baseline across G parallel rollouts, paired with verifiable outcome checkers (RLVR).
2. **Why it helps:** Subtracting the prompt-group mean reward cancels question-difficulty variance without training or storing a separate critic model, while exact checkers (math/code verifiers) eliminate style-based reward hacking.
3. **Why that matters:** It removes both critic memory/instability overhead and learned-proxy loopholes on verifiable reasoning tasks.
4. **Simple picture:** Instead of hiring a full-time handicap predictor to guess how tough every trivia question is, you ask eight teammates to answer the same question and reward whoever beats the group's average score on the official answer key.
5. **What would disprove it:** Compare policy-gradient variance on a multi-prompt verifiable task under raw REINFORCE (no baseline) versus prompt-grouped GRPO/RLOO (G=8 rollouts); if subtracting the group mean did not slash gradient variance sharply without a critic network, this explanation would be falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Grading a golf tournament against the day's field average on the same windy course instead of relying on an imperfect weather-handicap formula.
- **Where the analogy breaks:** Golf scores are single numbers, whereas LLM GRPO broadcasts one final outcome advantage back across hundreds or thousands of generated reasoning tokens.
- **Boundary / counterexample:** If a prompt is so hard (or so easy) that all G tries score 0 (or all score 1), the group standard deviation is zero and GRPO gets zero learning signal on that prompt.
- **Transfer puzzle:** A sales team runs A/B tests across 50 cities with wildly different baseline demand; rewarding reps on raw sales volume creates chaotic bonuses until managers score each rep relative to peers in the same city. *Why does comparing peers inside the same city stabilize learning without building a city-demand forecasting model, and when does it fail?*
  - *Strong answer:* Connects same-city peer averaging to prompt-group variance reduction (critic-free baseline) and identifies the failure mode when all peers in a city get identical scores (zero variance).
  - *Common misconception:* Claims raw volume without a baseline gives the exact same signal-to-noise ratio.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **GRPO / RLOO (Group-Relative / Leave-One-Out Policy Optimization)** (scoring a group of tries against their own prompt average to drop the critic model), **RLVR (Reinforcement Learning with Verifiable Rewards)** (training reasoning policies against exact pass-fail checkers instead of noisy style judges), **Policy Gradient Variance Reduction** (subtracting a prompt baseline so easy and hard questions do not drown out the learning signal), **Critic Memory Overhead** (the extra model weights and optimizer states PPO must hold for its value network)
- **Source:** `research/deep-surveys/policy-gradients-ppo-grpo-and-rlvr-reasoning.md` (SHA-256: `82748ba4d85c93a7…`)
- **What proof does not establish:** GRPO + RLVR drives strong gains on verifiable math and code, but does not eliminate reward hacking on open-ended tasks where no exact checker exists.
