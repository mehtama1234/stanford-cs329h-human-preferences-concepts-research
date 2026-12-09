# Why do fresh side-by-side comparisons beat old datasets and 1-to-5 scores? — Clean Companion Writeup

> **Domain:** `stanford-cs329h-human-preferences-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why do fresh side-by-side comparisons from the model being trained inform alignment far better than old public datasets or 1-to-5 ratings?

People are shaky when asked to grade one answer on a 1-to-5 scale, but they spot which answer in a pair is better right away. Using fresh pairs written by the model you are actually training teaches the exact boundary where it slips. Even clean pairs still carry taste clashes and rater bias when rolled into one score.

## 2. 5-Rung Why-Ladder
1. **What changed:** Modern RLHF pipelines collect side-by-side Likert rankings (reduced to chosen/rejected pairs) generated on-policy from the current model family, while separating prompt authors from response raters.
2. **Why it helps:** Pairwise comparisons remove per-rater calibration drift present in absolute 1-5 ratings, and on-policy rollouts place preference labels directly on the current checkpoint's actual error distribution rather than stale external models.
3. **Why that matters:** It gives reward models and DPO sharp decision boundaries where the policy currently generates mistakes, while mitigating sycophancy when raters differ from prompt authors.
4. **Simple picture:** An optometrist flipping two lenses ('better 1 or 2?') on your current prescription instead of asking you to rate blurry street signs from 1 to 5 using last year's glasses.
5. **What would disprove it:** Train two identical reward models from the same SFT checkpoint—one on 20K on-policy pairs from that checkpoint and one on 20K stale off-policy pairs from unrelated models; if the stale off-policy dataset yields equal or higher policy win-rate, the on-policy information explanation is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** Tasting two cups of coffee side by side to pick the smoother roast instead of scoring single cups from 1 to 10 on different mornings.
- **Where it breaks:** Coffee tasters agree on basic bitterness, whereas diverse human populations hold genuinely conflicting or cyclic preferences that no single scalar score can satisfy.

## 4. Active-Recall Transfer Check
- **Scenario:** A company downloads a two-year-old public preference dataset from older chatbots to align its brand-new coding model, and lets the engineers who wrote test prompts also grade their own favorite replies.
- **Question:** *Why will reward modeling struggle here, and what two collection changes fix the signal?*
- **Strong answer:** Identifies distribution mismatch from stale off-policy data and self-grading sycophancy bias; recommends collecting fresh on-policy pairs from the new coding model and separating prompt authors from raters.
- **Common misconception:** Claims public preference datasets work identically regardless of which model generated the completions.
