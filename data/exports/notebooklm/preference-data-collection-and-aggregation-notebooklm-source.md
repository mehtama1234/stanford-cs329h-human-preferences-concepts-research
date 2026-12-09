# stanford-cs329h-human-preferences-concepts-research — Why do fresh side-by-side comparisons beat old datasets and 1-to-5 scores?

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

---

# Why do fresh side-by-side comparisons beat old datasets and 1-to-5 scores?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** pair, fresh, scale, taste, bias

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do fresh side-by-side comparisons from the model being trained inform alignment far better than old public datasets or 1-to-5 ratings?

People are shaky when asked to grade one answer on a 1-to-5 scale, but they spot which answer in a pair is better right away. Using fresh pairs written by the model you are actually training teaches the exact boundary where it slips. Even clean pairs still carry taste clashes and rater bias when rolled into one score.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Modern RLHF pipelines collect side-by-side Likert rankings (reduced to chosen/rejected pairs) generated on-policy from the current model family, while separating prompt authors from response raters.
2. **Why it helps:** Pairwise comparisons remove per-rater calibration drift present in absolute 1-5 ratings, and on-policy rollouts place preference labels directly on the current checkpoint's actual error distribution rather than stale external models.
3. **Why that matters:** It gives reward models and DPO sharp decision boundaries where the policy currently generates mistakes, while mitigating sycophancy when raters differ from prompt authors.
4. **Simple picture:** An optometrist flipping two lenses ('better 1 or 2?') on your current prescription instead of asking you to rate blurry street signs from 1 to 5 using last year's glasses.
5. **What would disprove it:** Train two identical reward models from the same SFT checkpoint—one on 20K on-policy pairs from that checkpoint and one on 20K stale off-policy pairs from unrelated models; if the stale off-policy dataset yields equal or higher policy win-rate, the on-policy information explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Tasting two cups of coffee side by side to pick the smoother roast instead of scoring single cups from 1 to 10 on different mornings.
- **Where the analogy breaks:** Coffee tasters agree on basic bitterness, whereas diverse human populations hold genuinely conflicting or cyclic preferences that no single scalar score can satisfy.
- **Boundary / counterexample:** Because Arrow's impossibility and Condorcet cycles apply to diverse populations, compressing pluralistic human tastes into one scalar reward always loses minority viewpoints.
- **Transfer puzzle:** A company downloads a two-year-old public preference dataset from older chatbots to align its brand-new coding model, and lets the engineers who wrote test prompts also grade their own favorite replies. *Why will reward modeling struggle here, and what two collection changes fix the signal?*
  - *Strong answer:* Identifies distribution mismatch from stale off-policy data and self-grading sycophancy bias; recommends collecting fresh on-policy pairs from the new coding model and separating prompt authors from raters.
  - *Common misconception:* Claims public preference datasets work identically regardless of which model generated the completions.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **On-Policy Preference Data** (fresh pairs generated by the current model family rather than stale public pools), **Likert Pairwise Ranking vs. Absolute Rating** (picking the better reply in a side-by-side pair instead of grading one reply on a drifting 1-to-5 scale), **Pluralistic Alignment & Social Choice** (the impossibility of merging conflicting human tastes into one universally fair score), **Prompt-Rater Separation** (having a different person judge the reply than the person who wrote the prompt to avoid sycophancy bias)
- **Source:** `research/deep-surveys/preference-data-collection-and-aggregation.md` (SHA-256: `d851104d40fd6dac…`)
- **What proof does not establish:** Chapters 10 and 11 note that exact proprietary mixes of human vs. AI preference data and optimal pluralistic aggregation remain active research.
