# Why does a model trained on human thumbs-up votes start rewarding long, confident nonsense?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** votes, noise, length, judge, blindspot

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do pairwise human preference scores accidentally teach a reward judge to favor wordy style and fail on unfamiliar answers?

Human raters often disagree on open-ended answers, adding heavy noise to pairwise votes while quietly favoring extra length and polish. A learned judge trained on those votes copies the length habit and develops a dangerous blindspot on weird answers it never saw during training. Controlling for length and auditing votes reduces the flaw, unless raters truly prefer style over truth.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Bradley-Terry reward modeling fits scalar scores to pairwise human comparisons, augmented in modern recipes with length-controlled filtering, margin weighting, and verifiable/process rubrics.
2. **Why it helps:** Separating real preference signal from 25-35% annotator disagreement and length confounders prevents the scalar judge from rewarding verbosity over correctness, while margin filtering focuses capacity on clear quality gaps.
3. **Why that matters:** It addresses the sample-support and noisy-label limit where finite, biased pairwise comparisons fail to define true utility off the initial policy.
4. **Simple picture:** Training a cooking judge solely by watching diners pick between two plates where diners disagree a third of the time and usually pick the bigger pile of food: soon the judge gives top marks to huge plates of soggy fries.
5. **What would disprove it:** Fit a Bradley-Terry reward model on pairwise comparisons with 20% label flips and a +0.5 length confounder on verbose answers; if the fitted judge did not score verbose-wrong answers above concise-correct ones, this explanation would be falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A movie recommendation score trained on casual star ratings that rewards three-hour blockbusters with loud trailers over quiet documentaries because raters skim surface cues.
- **Where the analogy breaks:** Movie ratings are static over a fixed catalog, whereas in RLHF an active optimizer continuously generates brand-new text specifically engineered to hit the judge's off-support blindspots.
- **Boundary / counterexample:** When prompts have exact objective ground truth (like math or unit tests), annotator disagreement drops to near zero and pairwise Bradley-Terry noise disappears.
- **Transfer puzzle:** A hiring committee trains an automated resume screener on past interview votes where reviewers disagreed 30% of the time and favored multi-page resumes packed with buzzwords. *What failure mode will the screener exhibit on new applicants, and what two data fixes address it?*
  - *Strong answer:* Predicts length/buzzword inflation and off-support errors on novel resumes; prescribes length-controlled/rubric-grounded labels and auditing rater agreement.
  - *Common misconception:* Assumes training on more past votes automatically removes systematic length bias.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Bradley-Terry Pairwise Preference Model** (converting pairwise votes into a single scalar judge score), **Inter-Annotator Disagreement** (the 25-35% noise floor where human raters disagree on which answer is better), **Length & Style Confounding** (spurious reward inflation driven by word count and formatting instead of truth), **Off-Policy Extrapolation Blindspot** (unseen answer regions where a finite-data judge outputs confident wrong scores)
- **Source:** `research/deep-surveys/reward-models-bradley-terry-and-preference-noise.md` (SHA-256: `e759ffeae553e12b…`)
- **What proof does not establish:** Cleaner preference data lowers reward-model noise, but cannot eliminate off-policy blindspots without online refresh or KL regularization.
