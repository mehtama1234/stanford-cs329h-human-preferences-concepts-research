# stanford-cs329h-human-preferences-concepts-research — Why does learning only from old saved comparisons miss brand-new mistakes a model invents later?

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

---

# Why does learning only from old saved comparisons miss brand-new mistakes a model invents later?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** saved, margin, drift, fresh, feedback

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can offline preference training widen the gap between saved good and bad answers while secretly letting the model drift into brand-new errors?

Offline preference training only scores old saved answer pairs, so a model can widen the margin between them while pushing both downward and letting probability drift onto unseen mistakes. Generating fresh answers from the updated model and scoring them immediately gives live feedback on whatever errors appear today. Offline training works well only when the model barely moves away from the saved dataset.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Online RL (PPO/GRPO) and iterative Rejection Sampling generate fresh on-policy rollouts each round, whereas offline DPO optimizes a fixed dataset of pre-collected winner/loser pairs.
2. **Why it helps:** Scoring fresh samples from the current policy directly penalizes newly invented failure modes (closing the off-support likelihood-displacement leak), whereas fixed offline pairs only constrain relative margins on stale completions.
3. **Why that matters:** It overcomes the finite-sample offline support limit where optimizing margins on old data leaks probability mass onto unpenalized out-of-distribution errors.
4. **Simple picture:** Coaching a basketball player purely by watching last year's game tape without ever watching them shoot today: they may stop last year's bad habits while inventing a brand-new hitch that never appears on the old tape.
5. **What would disprove it:** Track winner-vs-loser log-probability margin alongside probability mass on an unseen off-support garbage action under pure offline DPO versus on-policy feedback; if offline DPO could not raise the winner-loser margin while leaking probability onto unseen garbage, this explanation would be falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A spam filter trained only on last year's saved spam emails easily beats old examples while missing new scam templates that spammers invent after the filter deploys.
- **Where the analogy breaks:** In spam filtering an external adversary invents new scams, whereas in offline DPO the model's own gradient updates shift probability mass onto unpenalized tokens (likelihood displacement).
- **Boundary / counterexample:** When the KL budget is very tight (tiny step away from the reference model) and the saved dataset was sampled from the exact same checkpoint, offline DPO stays nearly on-policy and performs close to online RL.
- **Transfer puzzle:** A self-driving planner is trained only on recorded human dashcam clips without ever testing its own steering trajectories in simulation; on the road, tiny steering errors push it onto the gravel shoulder where no human clips exist. *Why did offline replay fail here, and what online loop fixes it?*
  - *Strong answer:* Identifies offline distribution shift / missing off-policy support on the gravel shoulder, and prescribes online rollouts with live feedback (DAgger / online RL) on the planner's own visited states.
  - *Common misconception:* Claims training longer on the exact same recorded center-lane clips will teach gravel recovery.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Direct Preference Optimization (DPO)** (training directly on saved winner-loser margins without a separate reward model), **Likelihood Displacement / Offline Distribution Shift** (probability drift away from both saved answers onto unseen errors), **Rejection Sampling (Best-of-N SFT)** (sampling fresh answers, keeping only top-scored ones, and fine-tuning on them), **On-Policy Rollout Feedback** (scoring fresh completions from the live policy so new mistakes get caught immediately)
- **Source:** `research/deep-surveys/direct-alignment-dpo-vs-online-rl.md` (SHA-256: `b29484e2677f98d0…`)
- **What proof does not establish:** Online rollouts fix offline support drift, but still fail if the online reward model itself is biased or unregularized.
