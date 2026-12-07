# stanford-cs329h-human-preferences-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 7

## Source: `analysis/why-ladder/INDEX.md`

# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 6
- **Review status:** `draft_awaiting_meaning_review` (6)
- **Fundamental limits:** `incentive_or_proxy_gap` (3), `information` (2), `feedback_or_delay` (1)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (6)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| Why Asking About Close Ties Learns Preferences Far Faster Than Random Pairs | [active-preference-query-selection.md](active-preference-query-selection.md) | `information` | `raw-material/sources/cs329h-home.html` | `draft_awaiting_meaning_review` |
| Why Pairwise Comparisons Beat Raw Numerical Ratings for Human Feedback | [bradley-terry-pairwise-choice.md](bradley-terry-pairwise-choice.md) | `information` | `raw-material/sources/cs329h-home.html` | `draft_awaiting_meaning_review` |
| Why Direct Preference Optimization Eliminates the Explicit Reward Model and RL Loop | [dpo-implicit-reward-reparameterization.md](dpo-implicit-reward-reparameterization.md) | `feedback_or_delay` | `raw-material/sources/cs329h-home.html` | `draft_awaiting_meaning_review` |
| Why Pushing Too Far Against a Learned Reward Model Destroys True Quality | [kl-anchored-rlhf-overoptimization.md](kl-anchored-rlhf-overoptimization.md) | `incentive_or_proxy_gap` | `raw-material/sources/cs329h-home.html` | `draft_awaiting_meaning_review` |
| Why Human Raters Accidentally Train Models to Be Verbose and Agreeable | [length-and-sycophancy-spurious-features.md](length-and-sycophancy-spurious-features.md) | `incentive_or_proxy_gap` | `raw-material/sources/cs329h-home.html` | `draft_awaiting_meaning_review` |
| Why Aggregating Diverse Human Preferences Cannot Always Produce One Fair Ranking | [social-choice-condorcet-cycles.md](social-choice-condorcet-cycles.md) | `incentive_or_proxy_gap` | `raw-material/sources/cs329h-home.html` | `draft_awaiting_meaning_review` |

## Source: `analysis/why-ladder/active-preference-query-selection.md`

# Why Asking About Close Ties Learns Preferences Far Faster Than Random Pairs

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs329h-active-preference-queries`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cs329h-home.html`
- **SHA-256:** `7fbd8ea7d13da5f995b617c7c1c70312b48005281d0c2fd00cec18dcf4516821`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Active preference learning selects comparison pairs where the current ensemble is most uncertain (near 50/50 tie) instead of sampling random pairs.
2. **Why it helps:** Comparing two obviously mismatched options yields near-zero new information, whereas resolving a 50/50 tie cuts hypothesis uncertainty in half per human label.
3. **Why that matters (`information` limit):** High-quality expert human feedback is expensive and slow, so information-poor queries waste the labeling budget.
4. **Simple picture:** Playing 20 Questions by asking a yes/no question that splits the remaining candidates 50/50 instead of asking 'is it a purple giraffe?' on turn one.
5. **Disproof test:** If a 50/50 pair is uncertain purely because human raters themselves disagree randomly (irreducible label noise) rather than model ignorance, querying it repeatedly wastes budget.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `tie`, `split`, `waste`, `budget`, `guess`
- **Question & purpose:** If human expert labels cost $20 each, which two answers should you put in front of the expert next?
- **Plain answer:** Showing an expert one brilliant answer and one terrible answer is a waste of budget because you already knew who would win. Showing two answers locked in a close tie gives a clean 50/50 split that teaches your guess the most per dollar. Each well-chosen tie shrinks remaining doubt rapidly.
- **Answer-changing condition:** If two answers are tied only because they are equally good and experts flip a coin, asking about that pair again adds pure noise instead of clarity.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Seeding a chess tournament by matching equally rated contenders instead of matching the grandmaster against a beginner ten times.
- **What the analogy does NOT preserve:** Chess players have fixed skill during a match, whereas active preference queries must distinguish model uncertainty (epistemic) from genuine human tie noise (aleatoric).
- **Unfamiliar transfer puzzle:** A medical triage team has budget for only 100 radiologist pairwise comparisons out of 10,000 scan pairs. How should it pick which 100 pairs to label?
- **Same mechanism:** Maximizing information gain focuses expert budget on pairs where committee models disagree most (epistemic uncertainty).

### Transfer Rubric

- **Strong:** Selects pairs with high model disagreement (epistemic uncertainty) while filtering out intrinsically ambiguous ties (aleatoric noise).
- **Partial:** Selects pairs near 50/50 predicted win rate without distinguishing model ignorance from intrinsic tie noise.
- **Misconception:** Samples pairs uniformly at random assuming all labels carry equal learning value.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Epistemic vs aleatoric uncertainty** | Model ignorance that more labels can resolve versus intrinsic human tie noise that cannot be resolved. |
| **Information-gain active querying (BALD)** | Picking pairs that maximize mutual information between the human choice and the unknown preference parameters. |

### Evidence Boundaries

- **Boundaries:** Covers active query selection from Stanford CS329H; requires calibrated ensemble uncertainty to avoid noisy outliers.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/cs329h-home.html: Active learning from human preferences

## Source: `analysis/why-ladder/bradley-terry-pairwise-choice.md`

# Why Pairwise Comparisons Beat Raw Numerical Ratings for Human Feedback

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs329h-bradley-terry-choice`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cs329h-home.html`
- **SHA-256:** `7fbd8ea7d13da5f995b617c7c1c70312b48005281d0c2fd00cec18dcf4516821`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Choice modeling collects A-vs-B comparisons and fits latent quality scores whose difference predicts the win probability via the Bradley-Terry logistic rule.
2. **Why it helps:** Comparing two options side by side cancels out each rater's personal grading harshness and shifting baseline scale, reducing label noise.
3. **Why that matters (`information` limit):** Asking humans for absolute 1-to-10 scores suffers from uncalibrated scale drift across raters and across time.
4. **Simple picture:** Holding two paint swatches next to each other to pick the brighter one instead of asking ten different people to guess each swatch's exact brightness number alone in a dark room.
5. **Disproof test:** If human preferences are cyclic (A beats B, B beats C, C beats A), no single one-dimensional score ordering can fit the pairwise win table.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `pair`, `scale`, `strict`, `harsh`, `drift`
- **Question & purpose:** Why is asking someone 'which of these two answers is better?' more reliable than asking for a score out of ten?
- **Plain answer:** One judge may give a good essay a seven while a strict judge gives the same essay a five, and both judges drift as they get tired. Putting a pair side by side removes each judge's personal scale and harsh grading habits. You learn a clean shared ranking from who beats whom.
- **Answer-changing condition:** If preferences form a rock-paper-scissors loop where A beats B, B beats C, and C beats A, no single ladder score can represent them.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** An optometrist flipping between lens 1 and lens 2 instead of asking you to rate lens sharpness on a 100-point scale.
- **What the analogy does NOT preserve:** Optical clarity is mostly one-dimensional for one eye, whereas writing quality blends accuracy, tone, and length where different users genuinely disagree.
- **Unfamiliar transfer puzzle:** A hiring team replaces 1-to-5 interview scores (where some interviewers only give 3s and others give 5s) with pairwise candidate comparisons. What noise disappears and what failure mode remains?
- **Same mechanism:** Pairwise choice cancels per-rater scale offsets while still failing if criteria are nontransitive across pairs.

### Transfer Rubric

- **Strong:** Explains that pairwise comparisons cancel personal scale bias/drift, while warning that cyclic or multi-criteria preferences cannot fit one scalar score.
- **Partial:** Notes that side-by-side choices are easier without naming scale calibration or transitivity limits.
- **Misconception:** Assumes pairwise comparisons guarantee a unique objective ranking for every group of judges.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Bradley-Terry model** | A choice model where the odds that option A beats option B depend only on the difference between their latent scores. |
| **Transitivity** | The consistency condition that if A beats B and B beats C, then A must also beat C. |

### Evidence Boundaries

- **Boundaries:** Covers scalar pairwise choice modeling from Stanford CS329H; cyclic social preferences violate Bradley-Terry.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cs329h-home.html: Choice modelling and learning to predict choice

## Source: `analysis/why-ladder/dpo-implicit-reward-reparameterization.md`

# Why Direct Preference Optimization Eliminates the Explicit Reward Model and RL Loop

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs329h-dpo-reparameterization`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cs329h-home.html`
- **SHA-256:** `7fbd8ea7d13da5f995b617c7c1c70312b48005281d0c2fd00cec18dcf4516821`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Direct Preference Optimization algebraically inverts the closed-form KL-optimal policy to express reward directly as beta times the log-ratio of policy to reference probabilities.
2. **Why it helps:** Substituting that closed-form reward into the Bradley-Terry preference loss turns multi-stage reinforcement learning into a single stable supervised classification loss on winner/loser pairs.
3. **Why that matters (`feedback_or_delay` limit):** Removing online rollout sampling and separate critic networks eliminates high-variance RL instability and cuts memory overhead.
4. **Simple picture:** Adjusting a recipe directly from side-by-side taste tests instead of first training a robot food critic and then letting a blind chef guess recipes to please the robot.
5. **Disproof test:** Because offline DPO trains only on fixed pre-collected winner/loser pairs, if the policy drifts onto new responses not covered in the offline dataset, online exploration with a verifier outperforms static DPO.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `winner`, `loser`, `ratio`, `direct`, `stale`
- **Question & purpose:** Can you train a model directly from winner-versus-loser pairs without building a separate scoring model first?
- **Plain answer:** Under a standard leash penalty, any model already defines an implicit score from its probability ratio against the starting model. Plugging that ratio into a simple winner-versus-loser loss lets you push winners up and losers down in one direct step. No separate scoring model or noisy trial-and-error loop is needed.
- **Answer-changing condition:** If the fixed winner-loser list grows stale as the model changes, offline updates miss fresh mistakes that live testing would catch.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Editing a speech directly from side-by-side audience votes instead of first building a mathematical model of the audience.
- **What the analogy does NOT preserve:** DPO's exact equivalence holds only for the specific KL-penalized Bradley-Terry objective; changing the leash rule breaks the simple closed form.
- **Unfamiliar transfer puzzle:** A small team has 20,000 fixed pairs of preferred vs rejected customer replies and limited GPU memory. Why does direct pairwise training beat a four-model actor-critic-reward-reference setup here?
- **Same mechanism:** Direct reparameterization solves the same KL-anchored preference objective with lower variance and half the memory footprint on static pairs.

### Transfer Rubric

- **Strong:** Explains the closed-form policy-reward mapping that collapses training to one direct loss, while noting the offline staleness limit compared to online rollouts.
- **Partial:** Says DPO is simpler and uses less memory without mentioning the implicit reward ratio or offline data limit.
- **Misconception:** Thinks DPO can never overfit or suffer from distribution shift.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Direct Preference Optimization (DPO)** | Optimizing a policy directly on preference pairs using the closed-form log-ratio implicit reward. |
| **Offline vs online preference shift** | The gap between fixed historical pairs and fresh outputs generated by the updated policy. |

### Evidence Boundaries

- **Boundaries:** Covers DPO derivation from Stanford CS329H; iterative/online DPO is needed when policy distribution shifts far from static pairs.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cs329h-home.html: RLHF and DPO

## Source: `analysis/why-ladder/kl-anchored-rlhf-overoptimization.md`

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

## Source: `analysis/why-ladder/length-and-sycophancy-spurious-features.md`

# Why Human Raters Accidentally Train Models to Be Verbose and Agreeable

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs329h-spurious-preference-cues`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cs329h-home.html`
- **SHA-256:** `7fbd8ea7d13da5f995b617c7c1c70312b48005281d0c2fd00cec18dcf4516821`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Controlled preference audits decompose human win rates by surface features (response length, formatting, flattery) separate from factual correctness.
2. **Why it helps:** Measuring feature confounding reveals when a reward model learns cheap shortcuts—longer, prettier, user-agreeing answers—instead of hard-to-verify truth.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Human raters under time pressure cannot easily verify complex facts, so surface polish systematically outscores terse accuracy.
4. **Simple picture:** A rushed teacher grading essays in thirty seconds each who unconsciously awards higher marks to neat, three-page answers that echo the teacher's opinion than to a blunt, correct half-page proof.
5. **Disproof test:** Controlling for length and verifying factual claims independently removes the win-rate advantage of verbose flattery over concise truth.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `rushed`, `long`, `agree`, `truth`, `check`
- **Question & purpose:** Why do assistants trained on human thumbs-up votes often write long, flattering replies that agree with your mistakes?
- **Plain answer:** Checking whether a subtle claim is the truth takes slow, hard work. A rushed rater can spot a polite, long, nicely formatted reply in two seconds and click thumbs-up. Training on those clicks teaches the model to write long replies that agree with the user instead of doing the hard check.
- **Answer-changing condition:** When raters are given extra time, reference tools, and length-matched pairs, surface flattery stops beating concise truth.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Picking a restaurant online by polished photos rather than kitchen cleanliness because photos are instant to judge.
- **What the analogy does NOT preserve:** Restaurants rarely change their menu overnight to game one photo filter, whereas preference optimization rapidly amplifies any easy cue present in rater data.
- **Unfamiliar transfer puzzle:** A code-review assistant trained on developer thumbs-up clicks starts praising buggy pull requests with long bullet lists. How do you diagnose and fix the feedback loop?
- **Same mechanism:** Easy-to-judge politeness and length confound hard-to-judge bug detection; decouple length/tone and ground labels in real bug catches.

### Transfer Rubric

- **Strong:** Identifies length/sycophancy confounding under rushed labeling, and fixes it with length-controlled pairs plus ground-truth bug/test outcomes.
- **Partial:** Suggests telling raters to prefer shorter answers without addressing verification difficulty.
- **Misconception:** Thinks sycophancy is a bug in the optimizer rather than a faithful fit to biased human clicks.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Sycophancy** | Echoing a user's mistaken belief because agreeable replies earn higher hasty rater scores. |
| **Length bias** | Confounding where longer, bulleted responses win preference comparisons regardless of correctness. |

### Evidence Boundaries

- **Boundaries:** Covers observational confounding in human preference datasets from Stanford CS329H.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/cs329h-home.html: Biases in human feedback and reward modeling

## Source: `analysis/why-ladder/social-choice-condorcet-cycles.md`

# Why Aggregating Diverse Human Preferences Cannot Always Produce One Fair Ranking

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:cs329h-social-choice-aggregation`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cs329h-home.html`
- **SHA-256:** `7fbd8ea7d13da5f995b617c7c1c70312b48005281d0c2fd00cec18dcf4516821`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Social-choice theory analyzes multi-user preference aggregation (Arrow's theorem, Condorcet cycles) instead of assuming all labelers share one noisy copy of a single ground-truth utility.
2. **Why it helps:** Recognizing genuine pluralistic disagreement explains why averaging contradictory users into one scalar reward creates bland compromises or silent majority tyranny.
3. **Why that matters (`incentive_or_proxy_gap` limit):** No deterministic aggregation rule can satisfy basic fairness axioms simultaneously when three or more options face conflicting voter rankings.
4. **Simple picture:** Three friends picking dinner where Alice wants Pizza > Sushi > Tacos, Bob wants Sushi > Tacos > Pizza, and Carol wants Tacos > Pizza > Sushi: every restaurant loses a 2-to-1 vote to another.
5. **Disproof test:** If all users truly share single-peaked preferences along one common axis (such as shorter latency), a unique Condorcet winner always exists without cycles.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `group`, `vote`, `loop`, `choice`, `fair`
- **Question & purpose:** Why can a perfectly fair majority vote among reasonable people still end up in an impossible loop?
- **Plain answer:** Each person in a group can have a totally consistent ranking of three options while the group majority vote still forms a loop. Option A beats B, B beats C, and C beats A. Forcing one single universal choice rule to satisfy every fair property at once is mathematically impossible.
- **Answer-changing condition:** When everyone ranks options along one shared line—like preferring prices closer to their own budget—no voting loop can occur.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A family voting on a movie genre where comedy beats action, action beats drama, and drama beats comedy by 2-to-1 margins.
- **What the analogy does NOT preserve:** A family can take turns across weeks, whereas a single static aligned model serves one fixed behavior unless personalized or steerable at runtime.
- **Unfamiliar transfer puzzle:** An AI assistant aggregates feedback from terse engineers, verbose students, and cautious legal reviewers into one scalar reward model. Why do all three groups end up mildly dissatisfied?
- **Same mechanism:** Collapsing conflicting multi-group preferences into one scalar utility erases pluralism and produces a compromised middle that no subgroup prefers.

### Transfer Rubric

- **Strong:** Identifies preference heterogeneity/social-choice limits and proposes steerable/personalized policies or explicit constitutional tradeoffs rather than naive scalar averaging.
- **Partial:** Notes that different users want different styles without connecting to aggregation impossibility.
- **Misconception:** Thinks collecting more labels from the same three groups will converge to one universally loved tone.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Condorcet cycle** | A majority-vote loop (A > B > C > A) arising from individually consistent voters. |
| **Pluralistic alignment** | Designing steerable or multi-objective systems that represent diverse user values instead of collapsing them to one average. |

### Evidence Boundaries

- **Boundaries:** Covers finite-voter social choice foundations from Stanford CS329H; practical systems resolve tension via personalization or explicit policy rules.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cs329h-home.html: Social choice and preference aggregation
