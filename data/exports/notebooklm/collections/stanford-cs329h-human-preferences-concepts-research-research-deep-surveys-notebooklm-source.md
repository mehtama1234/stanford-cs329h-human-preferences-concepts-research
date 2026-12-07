# stanford-cs329h-human-preferences-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 4

## Source: `research/deep-surveys/direct-alignment-dpo-vs-online-rl.md`

# Direct Alignment (DPO) vs. Online RL & Rejection Sampling

- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/08-direct-alignment.md` (32,735 bytes; SHA-256 `346d6baa96e6...`).
  - `raw-material/extracted/rlhfbook/09-rejection-sampling.md` (15,732 bytes; SHA-256 `a104b0d971f1...`).
- **Dominant Fundamental Limit:** `sample_support` (offline preference pairs drift out of support as the policy updates, whereas online rollouts and iterative rejection sampling refresh on-policy support).

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

Direct Alignment Algorithms (`08-direct-alignment.md`)—led by **Direct Preference Optimization (DPO)**—substitute the closed-form KL-regularized optimal policy $r(x, y) = \beta \log \frac{\pi^*(y|x)}{\pi_{\text{ref}}(y|x)} + \beta \log Z(x)$ directly into the Bradley-Terry loss:
$$\mathcal{L}_{\text{DPO}}(\theta) = -\mathbb{E}\left[\log \sigma\left(\beta \log \frac{\pi_\theta(y_w|x)}{\pi_{\text{ref}}(y_w|x)} - \beta \log \frac{\pi_\theta(y_l|x)}{\pi_{\text{ref}}(y_l|x)}\right)\right]$$
This eliminates training a separate reward model and running an online RL loop, turning alignment into simple supervised classification. However, *The RLHF Book* (`08-direct-alignment.md`, `09-rejection-sampling.md`) highlights a decisive boundary:

1. **Offline Distribution Shift & Likelihood Displacement:**
   Offline DPO only ever sees fixed $(y_w, y_l)$ pairs from an older model. As $\pi_\theta$ changes, it can raise the *margin* between $y_w$ and $y_l$ while driving the absolute probability of **both** $y_w$ and $y_l$ downward (pushing probability mass onto unseen, unpenalized garbage tokens!).
2. **Online RL & Iterative Rejection Sampling Restore On-Policy Support:**
   Online PPO/GRPO and **Rejection Sampling (Best-of-N SFT, `09-rejection-sampling.md`)** continuously generate fresh completions from the *current* policy $\pi_\theta$, immediately scoring and suppressing whatever failure modes the current policy actually produces.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** DPO and KL-regularized RL share the same theoretical optimum *only* under infinite, full-support preference coverage; with finite offline data, offline DPO suffers distribution shift and likelihood displacement.
- **Industrial Lab Signal:** Frontier post-training stacks use Best-of-N Rejection Sampling and offline DPO as fast, stable warm-start stages, then switch to online RL (PPO/GRPO) or iterative online DPO to close the on-policy support gap.
- **Industry Production Reality:** Offline DPO is far cheaper and easier to engineer than distributed RL rollout engines, making it the pragmatic default for mid-scale customization—until iterative on-policy errors appear.
- **Gap Diagnosis:** Offline DPO removes RL infrastructure complexity by freezing the training distribution, trading away on-policy feedback precisely where the evolving policy invents new failure modes.

---

## 3. Observable Disproof Test

Track both the winner-vs-loser log-probability margin and the probability mass placed on an unseen off-support "garbage" action under (a) pure offline DPO updates versus (b) on-policy feedback that scores current policy samples. If offline DPO could not increase the winner-loser margin while leaking probability mass onto unseen out-of-support errors, the offline-support explanation would be falsified.

## Source: `research/deep-surveys/policy-gradients-ppo-grpo-and-rlvr-reasoning.md`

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

## Source: `research/deep-surveys/reward-models-bradley-terry-and-preference-noise.md`

# Bradley-Terry Reward Modeling, Annotator Disagreement & Preference Data Quality

- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/05-reward-models.md` (44,165 bytes; SHA-256 `83542f440b41...`).
  - `raw-material/extracted/rlhfbook/10-preferences.md` (20,735 bytes; SHA-256 `0cfb21ae6690...`).
  - `raw-material/extracted/rlhfbook/11-preference-data.md` (27,381 bytes; SHA-256 `d51ecffb21db...`).
- **Dominant Fundamental Limit:** `sample_support` (noisy, contradictory human preference pairs and sparse coverage off the reference policy make scalar reward models extrapolate poorly).

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

Standard RLHF turns qualitative human judgments into a scalar reward function $r_\phi(x, y)$ using the **Bradley-Terry pairwise preference model** (`05-reward-models.md`):
$$P(y_w \succ y_l \mid x) = \sigma\big(r_\phi(x, y_w) - r_\phi(x, y_l)\big)$$
Minimizing the negative log-likelihood $-\log \sigma(r_\phi(x, y_w) - r_\phi(x, y_l))$ trains a model to rank preferred completions above rejected ones. Yet three structural limits emerge immediately (`10-preferences.md`, `11-preference-data.md`):

1. **Irreducible Annotator Disagreement & Intransitivity:**
   Human raters routinely agree only 65–75% of the time on open-ended prompts; preferences are often context-dependent and even intransitive across annotators, capping maximum achievable Bradley-Terry accuracy well below 100%.
2. **Spurious Style & Length Confounders:**
   Because human raters and LLM judges systematically favor longer, formatted, confident-sounding answers, pairwise preference datasets leak strong length correlation into $r_\phi$ unless length-controlled or margin-weighted filtering is applied.
3. **Off-Distribution Support Gaps:**
   A reward model trained only on pairs sampled from an initial SFT policy has zero sample support on the weird, high-reward regions an RL optimizer later explores—causing confident extrapolation errors that seed reward hacking.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Pairwise Bradley-Terry estimation is shift-invariant and fails to identify true utility wherever preference cycles exist or RL policy updates leave the support of the preference dataset.
- **Industrial Lab Signal:** Modern post-training combines outcome reward models (ORMs), process reward models (PRMs), generative LLM-as-a-judge rubrics, and margin-filtered preference pairs (`05-reward-models.md`, `11-preference-data.md`).
- **Industry Production Reality:** Cleaning, de-duplicating, and auditing preference label consistency improves downstream alignment far more than switching reward-model loss variants.
- **Gap Diagnosis:** Treating a scalar Bradley-Terry score as an exact ground-truth utility hides 25–35% annotator noise, length bias, and zero off-policy sample support.

---

## 3. Observable Disproof Test

Fit a Bradley-Terry reward model on pairwise comparisons where 20% of labels are flipped by annotator disagreement plus a spurious +0.5 length bonus on verbose answers. If fitting on noisy, length-biased pairs did *not* inflate reward predictions for verbose-but-wrong answers over concise-and-correct ones, the noisy-preference explanation would be falsified.

## Source: `research/deep-surveys/rlhf-over-optimization-regularization-and-eval.md`

# Over-Optimization, KL Regularization, Synthetic Data & Post-Training Evaluation

- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/12-synthetic-data.md` (50,019 bytes; SHA-256 `db12625ae9fb...`).
  - `raw-material/extracted/rlhfbook/14-over-optimization.md` (17,217 bytes; SHA-256 `5a5a69021138...`).
  - `raw-material/extracted/rlhfbook/15-regularization.md` (28,022 bytes; SHA-256 `749bc0165739...`).
  - `raw-material/extracted/rlhfbook/16-evaluation.md` (26,872 bytes; SHA-256 `31bd28620807...`).
- **Dominant Fundamental Limit:** `incentive_or_proxy_gap` (Goodhart's Law: gold true utility peaks and then crashes as KL distance from the reference policy grows under proxy reward optimization).

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

*The RLHF Book* (`14-over-optimization.md`, `15-regularization.md`) documents the canonical **over-optimization curve** (Gao et al. scaling law): as a policy moves farther from its reference distribution $\pi_{\text{ref}}$—measured by $d = \sqrt{D_{\text{KL}}(\pi \| \pi_{\text{ref}})}$—proxy reward climbs monotonically, whereas **true ("gold") human utility follows an inverted-U curve**:
$$R_{\text{gold}}(d) \approx d \cdot (\alpha - \beta \log d)$$
Initially, pushing away from $\pi_{\text{ref}}$ genuinely improves helpfulness; past the peak, extra optimization pressure exploits errors in the proxy reward model (verbosity, sycophancy, markdown spam, degenerate loops) and true quality collapses!

1. **Regularization Levers (`15-regularization.md`):**
   Controlling $D_{\text{KL}}(\pi \| \pi_{\text{ref}})$ via per-token KL penalties, entropy bonuses, and early stopping keeps the policy near the peak of the gold curve.
2. **Synthetic Data & Model Collapse Risks (`12-synthetic-data.md`):**
   Synthetic preference and instruction data scale post-training cheaply, yet recursively training on unverified model outputs narrows diversity and amplifies judge biases unless grounded by human seeds or verifiable filters.
3. **Evaluation Blind Spots (`16-evaluation.md`):**
   LLM-as-a-judge leaderboards share the same style and length biases as reward models; trustworthy post-training evaluation combines length-controlled win rates, fresh unseen test suites, and verifiable task benchmarks.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** The Gao et al. over-optimization law formalizes Goodhart's Law as a smooth inverted-U function of $\sqrt{D_{\text{KL}}}$, proving larger reward models push the peak outward but never eliminate the eventual collapse.
- **Industrial Lab Signal:** Production post-training runs continuously monitor KL divergence, response length, entropy, and held-out gold/verifiable benchmarks to stop optimization *before* crossing the over-optimization cliff.
- **Industry Production Reality:** Unchecked RLHF or synthetic judge loops produce "slop"—overly apologetic, bullet-bloated answers that win automated judge tests while frustrating real users.
- **Gap Diagnosis:** Proxy reward and automated judge scores keep rising past the true-utility peak; without KL regularization and independent verifiable evaluations, post-training optimizes style over substance.

---

## 3. Observable Disproof Test

Evaluate the analytical over-optimization curve $R_{\text{proxy}}(d) = \alpha d$ vs. $R_{\text{gold}}(d) = d(\alpha - \beta \log(1 + d))$ across KL distance $d \in [0, 20]$ and compare unconstrained maximization against KL-penalized optimization. If true gold utility increased monotonically with unbounded KL distance $d$ instead of peaking and collapsing, the over-optimization explanation would be falsified.
