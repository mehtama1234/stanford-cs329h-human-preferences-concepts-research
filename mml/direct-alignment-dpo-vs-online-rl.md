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
