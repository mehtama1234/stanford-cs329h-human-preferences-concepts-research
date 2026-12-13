# stanford-cs329h-human-preferences-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-13`) | Files: 8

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

## Source: `research/deep-surveys/instruction-tuning-and-chat-formatting.md`

# Instruction Fine-Tuning & Chat Templates: Turning Base Predictors into Assistants

- **Pinned Primary Source:**
  - `raw-material/extracted/rlhfbook/04-instruction-tuning.md` (*RLHF Book, Chapter 4: Instruction Fine-Tuning*, Nathan Lambert; 17,237 bytes; SHA-256 `5cdb8d020bd9...`; sections: *Instruction Fine-Tuning*, *Chat Templates and the Structure of Instructions*, *Loss Masking*).
- **Dominant Fundamental Limit:** `sample_support` (pretraining already instills broad world knowledge, so a small, cleanly formatted instruction-response dataset teaches the assistant role boundary and stopping behavior).

---

## 1. First-Principles Mechanism (RLHF Book Chapter 4 Synthesis)

A base pretrained language model is trained solely on next-token continuation: given *"What is the capital of France?"*, it may simply continue with *"What is the capital of Germany? What is the capital of Italy?..."* (`04-instruction-tuning.md`). Instruction Fine-Tuning (IFT / SFT) turns that raw text predictor into a conversational assistant via two structural mechanisms:

1. **Role-Delimited Chat Templates (`system`, `user`, `assistant`):**
   A Jinja template (`apply_chat_template`) serializes multi-turn dictionaries into flat token sequences bounded by special control tokens (e.g., `<|im_start|>system ... <|im_end|>`, `<|im_start|>user ... <|im_end|>`, `<|im_start|>assistant\n`). Appending `<|im_start|>assistant\n` cues generation, and training on `<|im_end|>` teaches the model when to stop speaking.
2. **Assistant-Only Loss Masking:**
   During multi-turn SFT, cross-entropy loss is computed **only** on assistant response tokens, masking out `system` and `user` prompt tokens. Without masking, the model wastes gradient updates learning to imitate user questions rather than assistant answers.
3. **Foundation for Downstream Preference Tuning:**
   All downstream RLHF, DPO, and rejection-sampling stages reuse the exact same chat template as a shared protocol so preference pairs and rollouts remain on-format.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Unified text-to-text framing (T5, FLAN, T0) and small high-quality SFT datasets show that instruction tuning primarily surfaces and formats capabilities already latent in the pretrained weights rather than teaching vast new facts.
- **Industrial Lab Signal:** Frontier post-training pipelines (Tülu 3, OpenThoughts, Zephyr, Llama) standardize on strict Jinja chat templates, multi-turn assistant loss masking, and hierarchical system-prompt precedence.
- **Industry Production Reality:** A single mismatched special token, trailing newline, or unmasked prompt bug between SFT training and inference serving silently degrades instruction following and causes runaway generation past turn boundaries.
- **Gap Diagnosis:** Teams often treat SFT as teaching facts rather than teaching a conversational interface; clean role boundaries, exact template parity, and assistant-only loss masking matter far more than raw SFT token volume.

---

## 3. Observable Disproof Test

Fine-tune two identical base checkpoints on the same 50K multi-turn instruction dataset: one with assistant-only loss masking and exact chat-template parity at eval time, and one with unmasked loss (training on user prompts too) or a mismatched `<|im_end|>` token at eval. If unmasked / template-mismatched training achieved equal instruction-following win-rate and stop-token accuracy, the role-boundary explanation would be falsified.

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

## Source: `research/deep-surveys/preference-data-collection-and-aggregation.md`

# Preference Data Collection & Aggregation: Why On-Policy Rankings & Pluralism Matter

- **Pinned Primary Sources:**
  - `raw-material/extracted/rlhfbook/10-preferences.md` (*RLHF Book, Chapter 10: The Nature of Preferences*, Nathan Lambert; 20,735 bytes; SHA-256 `0cfb21ae6690...`; sections: *When Preference Replaces Correctness*, *Specifying Objectives*, *Social Choice*).
  - `raw-material/extracted/rlhfbook/11-preference-data.md` (*RLHF Book, Chapter 11: Preference Data*, Nathan Lambert; 27,381 bytes; SHA-256 `d51ecffb21db...`; sections: *Collecting Preference Data*, *On-Policy Data*, *Rankings vs. Ratings*, *Multiturn & Structured Data*).
- **Dominant Fundamental Limit:** `information` (human preferences are relative, context-dependent, and often intransitive across populations, so off-policy or uncalibrated data fails to inform the true decision boundary).

---

## 1. First-Principles Mechanism (RLHF Book Chapters 10 & 11 Synthesis)

Unlike factual QA, open-ended tasks (like writing a poem) have no single ground-truth label (`10-preferences.md`). RLHF bridges this gap using **preference data**, whose signal quality depends on three structural choices (`11-preference-data.md`):

1. **Relative Rankings Over Absolute Ratings:**
   Humans and AI judges are far more consistent at comparing two completions side-by-side (e.g., 5-point or 8-point Likert scales reduced to chosen/rejected pairs) than assigning calibrated 1–5 absolute scores across different raters. Importantly, the *chosen* completion need not be globally perfect—only strictly better than the *rejected* alternative.
2. **On-Policy Freshness Over Stale Off-Policy Pools:**
   A reward model or DPO policy trained on completions from unrelated models learns features of *those* models' styles rather than the decision boundary around the current checkpoint's actual outputs. Collecting preference pairs **on-policy** (from the current model family, e.g., post-SFT) keeps the supervision aligned with the errors the model actually makes.
3. **Pluralistic Aggregation & Rater Separation:**
   Social choice theory (Arrow's impossibility, Condorcet cycles) warns that aggregating diverse human preferences into one scalar reward function cannot satisfy every fairness axiom simultaneously. Moreover, if the same person writes the prompt and labels the response, sycophancy bias creeps in (`11-preference-data.md`).

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Decision theory and social choice theorems show that scalar reward models implicitly project multi-dimensional, context-dependent human values onto a single total order, losing minority preferences and cycle structure.
- **Industrial Lab Signal:** Labs spend hundreds of thousands to millions of dollars on iterative on-policy human preference collection (e.g., HelpSteer2/3-Preference, Claude/Llama 2 multi-stage RLHF) and separate prompt authoring from response judging.
- **Industry Production Reality:** Off-the-shelf static preference datasets from Hugging Face underperform on-policy pairs (RewardBench findings cited in Ch. 11), while A/B user feedback in production interfaces (like Chatbot Arena or thumbs up/down) suffers from speed-perception and interface biases.
- **Gap Diagnosis:** Treating preference data as a static, one-time commodity dataset fails because model distributions shift after every SFT/RL stage and because human preferences are noisy, relative, and pluralistic.

---

## 3. Observable Disproof Test

Train two identical reward models from the same SFT checkpoint: one on 20K **on-policy** preference pairs sampled from that SFT checkpoint, and one on 20K **off-policy** pairs from older unrelated models, then evaluate win-rate when optimizing the SFT policy. If the stale off-policy dataset produced equal or higher win-rate and calibration on the SFT policy's rollouts, the on-policy information-boundary explanation would be falsified.

## Source: `research/deep-surveys/rejection-sampling-and-best-of-n.md`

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

## Source: `research/deep-surveys/synthetic-data-and-constitutional-ai.md`

# Synthetic Data, Distillation & Constitutional AI: Scaling Supervision Without Collapse

- **Pinned Primary Source:**
  - `raw-material/extracted/rlhfbook/12-synthetic-data.md` (*RLHF Book, Chapter 12: Synthetic Data & Distillation*, Nathan Lambert; 50,019 bytes; SHA-256 `db12625ae9fb...`; sections: *The Roles of Synthetic Data*, *Distillation with Synthetic Data*, *Adapting Knowledge-Distillation for LMs*).
- **Dominant Fundamental Limit:** `sample_support` (human annotation is too slow and expensive to cover 1M+ prompts or 10B-token reasoning traces, so synthetic teachers, AI feedback, and principled filtering scale supervision—provided diversity and grounding prevent model collapse).

---

## 1. First-Principles Mechanism (RLHF Book Chapter 12 Synthesis)

Early RLHF assumed humans were the only viable source of demonstrations and preference labels (`12-synthetic-data.md`). Once GPT-4-class models crossed human reliability on instruction following and rubric judging, post-training shifted to **synthetic data and distillation**:

1. **Scale Jump (10M → 10B Tokens):**
   Datasets grew from Alpaca (52K prompts, ~10M tokens) to Tülu 3 (1M+ samples, ~500M tokens) and OpenThoughts 3 (~10B tokens of reasoning traces). Synthetic pipelines generate prompts, completions, preference pairs (UltraFeedback), and LLM-as-a-judge filters at a fraction of human cost.
2. **Offline vs. On-Policy Sequence Distillation:**
   Classic Knowledge Distillation (Hinton) matches soft per-token teacher logits ($\mathcal{L}_{\text{WORD-KD}}$), while Sequence-Level KD (Kim & Rush) trains the student on teacher-generated sequences $\hat{u}$. Modern reasoning models (Qwen3, DeepSeek, GLM-5) increasingly use **on-policy distillation**, where the student generates rollouts and a stronger teacher (or verifier/constitution) scores or provides token-level feedback on the student's own distribution.
3. **Avoiding Model Collapse:**
   Repeatedly training on unfiltered, single-model self-generations narrows the tail of the distribution (**model collapse**). Mixing in real/human seed data, using diverse teachers, deduplicating, and applying strict quality/verifier filters prevents collapse in practice.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Model-collapse theory shows iterative self-training without fresh external data or filtering erodes tail diversity, whereas theoretical and empirical follow-ups (Gerstgrasser et al., Feng et al.) prove that accumulating real + filtered synthetic data avoids collapse.
- **Industrial Lab Signal:** Frontier labs train massive internal teacher models (e.g., Claude Opus / Gemini Ultra) to distill skills into smaller serving models, and pair Constitutional AI / AI feedback with verifiable math/code checks.
- **Industry Production Reality:** Synthetic SFT data has largely replaced human writers for standard instruction following, yet human data remains a competitive moat at capability frontiers and for ground-truth evaluation benchmarks.
- **Gap Diagnosis:** Naive self-training ("model trains on its own raw outputs") amplifies errors and collapses diversity; synthetic data only scales capability when anchored by a stronger teacher, explicit constitutional principles, or external verifiers.

---

## 3. Observable Disproof Test

Run 5 iterative generations of fine-tuning a language model: (a) on unfiltered, unverified samples from its own previous generation (pure self-loop), versus (b) accumulating filtered samples scored by a fixed external verifier / stronger teacher, measuring tail-entropy and pass@1 across generations. If the unfiltered self-loop maintained equal tail diversity and accuracy over 5 generations, the collapse/grounding explanation would be falsified.
