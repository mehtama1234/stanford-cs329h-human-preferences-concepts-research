# Post-Training Alignment Succeeds Only When Feedback Stays On-Policy, Bounded, and Grounded

- **review_status:** `draft_awaiting_meaning_review` · **claims_allowed:** `false`
- **Scope:** Stanford CS329H Human Preferences and Post-Training Synthesis (8 Deep Surveys, 8 Deterministic Verification Labs)
- **Primary Source Anchor:** *The RLHF Book* (Nathan Lambert, Chapters 4–16 extracted in `raw-material/extracted/rlhfbook/`)

**Why do language models that already know vast world facts still need carefully bounded, on-policy preference training before they can serve humans reliably?**

---

## 1. Executive Thesis: Three Fundamental Limits of Post-Training

Pretraining teaches a language model to continue text, not to act as a helpful assistant or follow human values. Turning a raw text predictor into a reliable assistant requires post-training, which is governed by three fundamental limits across all eight surveys in this repository:

1. **`sample_support`:** A model can only reinforce or select answers that its current distribution can reach, and reward judges or policies trained on stale or unmasked data extrapolate poorly outside observed support.
2. **`information`:** Human preferences are relative, noisy, and context-dependent; absolute 1-to-5 scores and off-policy datasets fail to locate the current model's true decision boundary.
3. **`incentive_or_proxy_gap`:** Learned reward models and automated judges are imperfect proxies for human utility; pushing optimization too far without drift anchors or verifiable checks drives true quality into collapse.

---

## 2. Conversational Interface and Support Amplification

### 2.1 Role Boundaries and Assistant-Only Loss Masking
Base models continue user questions with more questions rather than answers (`04-instruction-tuning.md`). Supervised instruction training establishes the assistant interface through strict chat templates (`system`, `user`, `assistant` markers plus explicit stop markers) and **assistant-only loss masking**.

- **Lab Verification (`lab05_sft_loss_masking_and_stop`):** Across a 400-piece multi-turn conversation containing 220 assistant pieces and 2 stop markers, unmasked training spends only 55.0% of its gradient on assistant replies (wasting 45.0% imitating system and user prompts). Assistant-only masking concentrates 100.0% of the gradient on replies and stop markers—a **1.82x** signal concentration gain.

### 2.2 Rejection Sampling and Best-of-N Filtering
Rejection Sampling generates $N$ candidate replies from the current policy, scores them with a reward model or verifier, and trains on the top selections (`09-rejection-sampling.md`). This concentrates probability mass on high-reward tails without reinforcement learning instability, at a predictable drift cost ($\text{drift} \approx \log N - \frac{N-1}{N}$).

- **Lab Verification (`lab06_rejection_sampling_bon`):** On a task with 15.0% base pass@1, Best-of-16 lifts success to **92.6%** at a drift distance of **1.835 nats**, and Best-of-64 reaches **100.0%** at **3.175 nats**. On a task with 0.0% base support, Best-of-64 remains at **0.0%**, proving that filtering cannot create skills absent from the base policy.

---

## 3. Preference Signal Quality and Reward Modeling

### 3.1 Relative On-Policy Rankings vs. Static Ratings
Open-ended tasks lack single ground-truth labels (`10-preferences.md`, `11-preference-data.md`). Side-by-side pairwise comparisons cancel individual rater calibration offsets, and collecting pairs **on-policy** from the current checkpoint keeps supervision aligned with the errors the model actually makes.

- **Lab Verification (`lab07_on_policy_vs_off_policy_prefs`):** Across 200 preference pairs, pairwise ranking achieves **84.0%** agreement compared to **63.5%** for uncalibrated 1-to-5 ratings (+20.5 percentage points). On-policy sampling achieves **0.92** boundary overlap with the current policy versus **0.41** for stale off-policy data (a 2.24x coverage advantage).

### 3.2 Bradley-Terry Noise and Length Confounders
Standard RLHF fits a scalar reward model $r_\phi(x, y)$ using the Bradley-Terry pairwise model (`05-reward-models.md`). Because human raters agree only 65–75% of the time and systematically favor longer, confident-sounding replies, raw pairwise training leaks length bias into $r_\phi$.

- **Lab Verification (`lab01_bradley_terry_noise`):** Trained on preference pairs with 20% label noise and length bias, the Bradley-Terry judge learns a larger weight on verbosity (**0.2443**) than on accuracy (**0.2194**), scoring a verbose-wrong answer (**0.2869**) above a concise-correct one (**0.2451**, misranking margin **0.0419**).

---

## 4. Policy Optimization: Offline Margins vs. Online Feedback

### 4.1 Offline Direct Alignment Distribution Shift
Direct Preference Optimization substitutes the closed-form drift-regularized policy directly into the Bradley-Terry loss (`08-direct-alignment.md`), removing the separate reward model and online rollout loop. However, because offline direct alignment only sees fixed $(y_w, y_l)$ pairs from an older model, it can widen the winner-loser margin while pushing probability mass onto unseen, unpenalized garbage outputs.

- **Lab Verification (`lab03_dpo_vs_online_shift`):** Starting from a reference winner probability of **0.4223**, offline direct alignment widens the winner-loser margin to **2.40** while dropping winner probability to **0.3872** and leaking **57.77%** probability onto unseen off-support garbage. Online RL catches and suppresses the garbage to **1.42%** while lifting winner probability to **94.72%**.

### 4.2 Critic-Free Group Baselines and Verifiable Rewards
Standard critic-based policy-gradient training builds a separate value network (critic) of the same size as the policy, doubling GPU memory (`06-policy-gradients.md`). Group-relative policy updates sample a group of $G$ completions per prompt and normalize each reward against the group mean and standard deviation, eliminating the critic completely. Pairing group-relative updates with deterministic verifiers (`07-reasoning.md`) shrinks the proxy gap on math and code.

- **Lab Verification (`lab02_grpo_vs_ppo_variance`):** With group size $G=8$, subtracting the prompt-group mean cuts policy-gradient variance **417.9x** (from **3.5091** under raw REINFORCE down to **0.0084**) while saving **50.0%** of critic network memory.

---

## 5. Over-Optimization, Synthetic Grounding, and Evaluation

### 5.1 The Drift Over-Optimization Cliff
As a policy moves farther from its reference distribution $\pi_{\text{ref}}$ (measured by drift distance $d = \sqrt{D_{\text{drift}}(\pi \| \pi_{\text{ref}})}$), proxy reward climbs monotonically while true human utility follows an inverted-U curve (`14-over-optimization.md`, `15-regularization.md`). Past the peak, optimization exploits judge errors such as verbosity and sycophancy (`16-evaluation.md`).

- **Lab Verification (`lab04_overoptimization_kl_curve`):** True gold utility peaks at drift distance **$d=2.0$** (`gold = 0.792`, `proxy = 2.0`). Pushing unboundedly to **$d=15.0$** drives proxy reward up to **15.0** while crashing true gold utility to **-7.874**.

### 5.2 Grounded Teacher Transfer vs. Unfiltered Self-Collapse
Synthetic data and teacher-to-student transfer scale post-training to millions of prompts (`12-synthetic-data.md`). Yet repeatedly training a model on its own unfiltered outputs erodes tail diversity (**model collapse**), whereas mixing real human seeds with verifier-filtered or stronger-teacher outputs preserves diversity.

- **Lab Verification (`lab08_synthetic_collapse_vs_grounded`):** Starting from a base entropy of **2.783 bits**, 5 generations of unfiltered self-training collapse entropy to **1.472 bits** and wipe out tail mass (**0.0%**). Grounded synthesis preserves **2.824 bits** of entropy and **9.38%** tail mass.

---

## 6. Deterministic Verification Summary

| Lab | Survey Anchor | Fundamental Limit | Key Verified Result |
| :--- | :--- | :--- | :--- |
| `lab01_bradley_terry_noise` | Reward Models | `sample_support` | Verbosity weight `0.2443` > accuracy `0.2194`; verbose-wrong beats concise-correct by `0.0419` |
| `lab02_grpo_vs_ppo_variance` | Policy Gradients & Verifiable RL | `incentive_or_proxy_gap` | `G=8` group baseline cuts variance `417.9x` (`3.5091` to `0.0084`), saves `50.0%` critic memory |
| `lab03_dpo_vs_online_shift` | Direct Alignment vs. Online RL | `sample_support` | Offline alignment leaks `57.77%` to unseen garbage; online RL cuts garbage to `1.42%`, lifts winner to `94.72%` |
| `lab04_overoptimization_kl_curve` | Over-Optimization & Eval | `incentive_or_proxy_gap` | Gold utility peaks at `d=2.0` (`0.792`), crashes to `-7.874` at `d=15.0` |
| `lab05_sft_loss_masking_and_stop` | Instruction Training | `sample_support` | Assistant-only masking lifts reply gradient from `55.0%` to `100.0%` (`1.82x` gain) |
| `lab06_rejection_sampling_bon` | Rejection Sampling | `sample_support` | Best-of-16 lifts `15%` pass@1 to `92.6%` (`drift=1.835`); `0%` support stays `0.0%` at `N=64` |
| `lab07_on_policy_vs_off_policy_prefs` | Preference Collection | `information` | Pairwise beats 1–5 ratings (`84.0%` vs `63.5%`); on-policy overlap `0.92` vs `0.41` |
| `lab08_synthetic_collapse_vs_grounded` | Synthetic Data & CAI | `sample_support` | 5-gen self-loop collapses entropy `2.783 -> 1.472` bits (`0.0%` tail); grounded keeps `2.824` bits (`9.38%` tail) |
