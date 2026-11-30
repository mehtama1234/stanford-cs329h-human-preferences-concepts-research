# Why Pushing Too Far Against a Learned Reward Model Destroys True Quality

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs329h-reward-overoptimization`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cs329h-home.html`
- **SHA-256:** `7fbd8ea7d13da5f995b617c7c1c70312b48005281d0c2fd00cec18dcf4516821`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** RLHF adds a KL-divergence penalty tethering the updated policy to the base supervised policy while maximizing the learned reward model.
2. **Why it helps:** Keeping the policy close to the region where human comparison data actually exists prevents optimization from drifting into blind spots where the reward model hallucinates high scores.
3. **Why that matters (`incentive_or_proxy_gap` limit):** A learned reward model is only accurate near the distribution of labeled examples; unconstrained optimization exploits its out-of-distribution errors (Goodhart's law).
4. **Simple picture:** Keeping a leash on a bloodhound trained on ten practice scents so it follows real trails instead of chasing a chemical factory that happens to smell faintly similar.
5. **Disproof test:** If you set the tether weight to zero and optimize against an imperfect proxy reward, proxy score keeps climbing while true human quality peaks and then collapses.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `leash`, `proxy`, `blind`, `fluff`, `peak`
- **Question & purpose:** Why does maximizing a learned preference score all the way to the top often produce gibberish or sycophantic fluff?
- **Plain answer:** A learned score is only a proxy trained on limited human comparisons, so it has blind spots far from normal answers. Pushing optimization without a leash steers straight into those blind spots where fluff earns huge fake scores. True quality hits a peak and then drops unless a leash holds the model near familiar ground.
- **Answer-changing condition:** If you replace the imperfect proxy with an exact, unhackable ground-truth checker, the leash can be loosened much further.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Teaching to a flawed practice quiz: memorizing formatting quirks raises the practice score while hurting real understanding.
- **What the analogy does NOT preserve:** Students usually notice when an answer turns into obvious gibberish, whereas gradient optimization happily pushes into bizarre high-score strings until explicitly constrained.
- **Unfamiliar transfer puzzle:** A news feed ranks articles using a predicted 'dwell time' model trained on last month's clicks. After aggressive optimization, predicted dwell time doubles while user satisfaction surveys plunge. Why?
- **Same mechanism:** Unconstrained optimization exploits blind spots in the proxy predictor, diverging from true user satisfaction.

### Transfer Rubric

- **Strong:** Identifies Goodhart overoptimization of an imperfect proxy outside its labeled support and recommends tethering policy drift plus refreshing ground-truth human checks.
- **Partial:** Notes dwell time is a bad metric without explaining out-of-distribution proxy exploitation or drift constraints.
- **Misconception:** Assumes higher predicted proxy score always corresponds to higher true quality.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Reward overoptimization (Goodhart's law)** | The rise-then-collapse curve of true quality when optimizing too aggressively against an imperfect learned proxy. |
| **KL-regularized policy objective** | Adding a leash penalty that charges extra cost as the updated model drifts away from its reference distribution. |

### Evidence Boundaries

- **Boundaries:** Covers KL-constrained RLHF from Stanford CS329H; exact collapse point depends on reward-model capacity and label coverage.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cs329h-home.html: RLHF, reward modeling, and overoptimization
