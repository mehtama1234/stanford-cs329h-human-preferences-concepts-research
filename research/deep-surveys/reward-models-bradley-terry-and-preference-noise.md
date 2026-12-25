# Noisy Pairwise Votes and Length Bias Corrupt Scalar Reward Judges

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/05-reward-models.md` (44,165 bytes; SHA-256 `83542f440b41...`).
  - `raw-material/extracted/rlhfbook/10-preferences.md` (20,735 bytes; SHA-256 `0cfb21ae6690...`).
  - `raw-material/extracted/rlhfbook/11-preference-data.md` (27,381 bytes; SHA-256 `d51ecffb21db...`).
- **Dominant Fundamental Limit:** `sample_support` (noisy, contradictory human preference pairs and sparse coverage off the reference policy make scalar reward models extrapolate poorly).

**Why does a reward judge trained on human preference pairs score a long wrong answer above a short correct one?**

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

Standard RLHF turns qualitative human judgments into a scalar reward function $r_\phi(x, y)$ using the **Bradley-Terry pairwise preference model** (`05-reward-models.md`):
$$P(y_w \succ y_l \mid x) = \sigma\big(r_\phi(x, y_w) - r_\phi(x, y_l)\big)$$
Minimizing the negative log-likelihood $-\log \sigma(r_\phi(x, y_w) - r_\phi(x, y_l))$ trains a model to rank preferred completions above rejected ones. Yet three structural limits emerge immediately (`10-preferences.md`, `11-preference-data.md`):

1. **Irreducible Annotator Disagreement and Intransitivity:**
   Human raters routinely agree only 65–75% of the time on open-ended prompts; preferences are often context-dependent and even intransitive across annotators, capping maximum achievable Bradley-Terry accuracy well below 100%.
2. **Spurious Style and Length Confounders:**
   Because human raters and LLM judges systematically favor longer, formatted, confident-sounding answers, pairwise preference datasets leak strong length correlation into $r_\phi$ unless length-controlled or margin-weighted filtering is applied.
3. **Off-Distribution Support Gaps:**
   A reward model trained only on pairs sampled from an initial supervised instruction policy has zero sample support on the weird, high-reward regions an RL optimizer later explores—causing confident extrapolation errors that seed reward hacking.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Pairwise Bradley-Terry estimation is shift-invariant and fails to identify true utility wherever preference cycles exist or RL policy updates leave the support of the preference dataset.
- **Industrial Lab Signal:** Modern post-training combines outcome reward models (ORMs), process reward models (PRMs), generative LLM-as-a-judge rubrics, and margin-filtered preference pairs (`05-reward-models.md`, `11-preference-data.md`).
- **Industry Production Reality:** Cleaning, de-duplicating, and auditing preference label consistency improves downstream alignment far more than switching reward-model loss variants.
- **Gap Diagnosis:** Treating a scalar Bradley-Terry score as an exact ground-truth utility hides 25–35% annotator noise, length bias, and zero off-policy sample support.

---

## 3. Observable Disproof Test

Fit a Bradley-Terry reward model on pairwise comparisons where 20% of labels are flipped by annotator disagreement plus a spurious +0.5 length bonus on verbose answers. If fitting on noisy, length-biased pairs did *not* inflate reward predictions for verbose-but-wrong answers over concise-and-correct ones, the noisy-preference explanation would be falsified.
