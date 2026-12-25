# Side-by-Side On-Policy Rankings Reveal Boundaries That Static Ratings Miss

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Sources:**
  - `raw-material/extracted/rlhfbook/10-preferences.md` (*RLHF Book, Chapter 10: The Nature of Preferences*, Nathan Lambert; 20,735 bytes; SHA-256 `0cfb21ae6690...`; sections: *When Preference Replaces Correctness*, *Specifying Objectives*, *Social Choice*).
  - `raw-material/extracted/rlhfbook/11-preference-data.md` (*RLHF Book, Chapter 11: Preference Data*, Nathan Lambert; 27,381 bytes; SHA-256 `d51ecffb21db...`; sections: *Collecting Preference Data*, *On-Policy Data*, *Rankings vs. Ratings*, *Multiturn & Structured Data*).
- **Dominant Fundamental Limit:** `information` (human preferences are relative, context-dependent, and often intransitive across populations, so off-policy or uncalibrated data fails to inform the true decision boundary).

**Why do side-by-side comparisons on a model's own fresh outputs teach a clearer boundary than fixed 1-to-5 scores collected from older models?**

---

## 1. First-Principles Mechanism (RLHF Book Chapters 10 & 11 Synthesis)

Unlike factual question-answering, open-ended tasks (such as writing a poem) have no single ground-truth label (`10-preferences.md`). RLHF bridges this gap using **preference data**, whose signal quality depends on three structural choices (`11-preference-data.md`):

1. **Relative Rankings Over Absolute Ratings:**
   Humans and AI judges are far more consistent at comparing two completions side-by-side (e.g., 5-point or 8-point Likert scales reduced to chosen/rejected pairs) than assigning calibrated 1–5 absolute scores across different raters. Importantly, the *chosen* completion need not be globally perfect—only strictly better than the *rejected* alternative.
2. **On-Policy Freshness Over Stale Off-Policy Pools:**
   A reward model or direct-alignment policy trained on completions from unrelated models learns features of *those* models' styles rather than the decision boundary around the current checkpoint's actual outputs. Collecting preference pairs **on-policy** (from the current model family, e.g., post-instruction-tuning) keeps the supervision aligned with the errors the model actually makes.
3. **Pluralistic Aggregation and Rater Separation:**
   Social choice theory (Arrow's impossibility, Condorcet cycles) warns that aggregating diverse human preferences into one scalar reward function cannot satisfy every fairness axiom simultaneously. Moreover, if the same person writes the prompt and labels the response, sycophancy bias creeps in (`11-preference-data.md`).

---

## 2. Three-Lens Triangulation

- **Academia Signal:** Decision theory and social choice theorems show that scalar reward models implicitly project multi-dimensional, context-dependent human values onto a single total order, losing minority preferences and cycle structure.
- **Industrial Lab Signal:** Labs spend hundreds of thousands to millions of dollars on iterative on-policy human preference collection (e.g., HelpSteer2/3-Preference, Claude/Llama 2 multi-stage RLHF) and separate prompt authoring from response judging.
- **Industry Production Reality:** Off-the-shelf static preference datasets from public hubs underperform on-policy pairs (RewardBench findings cited in Ch. 11), while A/B user feedback in production interfaces (such as Chatbot Arena or thumbs up/down) suffers from speed-perception and interface biases.
- **Gap Diagnosis:** Treating preference data as a static, one-time commodity dataset fails because model distributions shift after every supervised instruction or RL stage and because human preferences are noisy, relative, and pluralistic.

---

## 3. Observable Disproof Test

Train two identical reward models from the same instruction-tuned checkpoint: one on 20K **on-policy** preference pairs sampled from that checkpoint, and one on 20K **off-policy** pairs from older unrelated models, then evaluate win-rate when optimizing the policy. If the stale off-policy dataset produced equal or higher win-rate and calibration on the policy's rollouts, the on-policy information-boundary explanation would be falsified.
