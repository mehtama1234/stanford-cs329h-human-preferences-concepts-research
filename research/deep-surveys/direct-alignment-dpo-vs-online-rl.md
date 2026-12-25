# Offline Preference Pairs Drift Out of Support When Policies Update

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/08-direct-alignment.md` (32,735 bytes; SHA-256 `346d6baa96e6...`).
  - `raw-material/extracted/rlhfbook/09-rejection-sampling.md` (15,732 bytes; SHA-256 `a104b0d971f1...`).
- **Dominant Fundamental Limit:** `sample_support` (offline preference pairs drift out of support as the policy updates, whereas online rollouts and iterative rejection sampling refresh on-policy support).

**Why does widening the score gap between a saved winner and a saved loser still let an updated model drift onto unseen garbage?**

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

Direct Alignment Algorithms (`08-direct-alignment.md`)—led by **Direct Preference Optimization**—substitute the closed-form drift-regularized optimal policy $r(x, y) = \beta \log \frac{\pi^*(y|x)}{\pi_{\text{ref}}(y|x)} + \beta \log Z(x)$ directly into the Bradley-Terry loss:
$$\mathcal{L}_{\text{align}}(\theta) = -\mathbb{E}\left[\log \sigma\left(\beta \log \frac{\pi_\theta(y_w|x)}{\pi_{\text{ref}}(y_w|x)} - \beta \log \frac{\pi_\theta(y_l|x)}{\pi_{\text{ref}}(y_l|x)}\right)\right]$$
This removes the need to train a separate reward model and run an online reinforcement learning (RL) loop, turning alignment into direct classification over saved pairs. However, *The RLHF Book* (`08-direct-alignment.md`, `09-rejection-sampling.md`) highlights a decisive boundary:

1. **Offline Distribution Shift and Likelihood Displacement:**
   Offline direct alignment only ever sees fixed $(y_w, y_l)$ pairs from an older model. As $\pi_\theta$ changes, it can raise the *margin* between $y_w$ and $y_l$ while driving the absolute probability of **both** $y_w$ and $y_l$ downward, shifting probability mass onto unseen, unpenalized garbage outputs.
2. **Online RL and Iterative Rejection Sampling Restore On-Policy Support:**
   Online critic-based or group-relative RL and **Rejection Sampling (Best-of-N supervised training, `09-rejection-sampling.md`)** continuously generate fresh completions from the *current* policy $\pi_\theta$, immediately scoring and suppressing whatever failure modes the current policy actually produces.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Direct preference alignment and drift-regularized RL share the same theoretical optimum *only* under infinite, full-support preference coverage; with finite offline data, offline direct alignment suffers distribution shift and likelihood displacement.
- **Industrial Lab Signal:** Frontier post-training stacks use Best-of-N Rejection Sampling and offline direct alignment as fast, stable warm-start stages, then switch to online RL (critic-based or group-relative) or iterative online direct alignment to close the on-policy support gap.
- **Industry Production Reality:** Offline direct alignment is far cheaper and easier to engineer than distributed RL rollout engines, making it the pragmatic default for mid-scale customization—until iterative on-policy errors appear.
- **Gap Diagnosis:** Offline direct alignment removes RL infrastructure complexity by freezing the training distribution, trading away on-policy feedback precisely where the evolving policy invents new failure modes.

---

## 3. Observable Disproof Test

Track both the winner-vs-loser log-probability margin and the probability mass placed on an unseen off-support garbage action under (a) pure offline direct alignment updates versus (b) on-policy feedback that scores current policy samples. If offline direct alignment could not increase the winner-loser margin while leaking probability mass onto unseen out-of-support errors, the offline-support explanation would be falsified.
