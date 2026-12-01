# Why does learning only from old saved comparisons miss brand-new mistakes a model invents later? — Clean Companion Writeup

> **Domain:** `stanford-cs329h-human-preferences-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can offline preference training widen the gap between saved good and bad answers while secretly letting the model drift into brand-new errors?

Offline preference training only scores old saved answer pairs, so a model can widen the margin between them while pushing both downward and letting probability drift onto unseen mistakes. Generating fresh answers from the updated model and scoring them immediately gives live feedback on whatever errors appear today. Offline training works well only when the model barely moves away from the saved dataset.

## 2. 5-Rung Why-Ladder
1. **What changed:** Online RL (PPO/GRPO) and iterative Rejection Sampling generate fresh on-policy rollouts each round, whereas offline DPO optimizes a fixed dataset of pre-collected winner/loser pairs.
2. **Why it helps:** Scoring fresh samples from the current policy directly penalizes newly invented failure modes (closing the off-support likelihood-displacement leak), whereas fixed offline pairs only constrain relative margins on stale completions.
3. **Why that matters:** It overcomes the finite-sample offline support limit where optimizing margins on old data leaks probability mass onto unpenalized out-of-distribution errors.
4. **Simple picture:** Coaching a basketball player purely by watching last year's game tape without ever watching them shoot today: they may stop last year's bad habits while inventing a brand-new hitch that never appears on the old tape.
5. **What would disprove it:** Track winner-vs-loser log-probability margin alongside probability mass on an unseen off-support garbage action under pure offline DPO versus on-policy feedback; if offline DPO could not raise the winner-loser margin while leaking probability onto unseen garbage, this explanation would be falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A spam filter trained only on last year's saved spam emails easily beats old examples while missing new scam templates that spammers invent after the filter deploys.
- **Where it breaks:** In spam filtering an external adversary invents new scams, whereas in offline DPO the model's own gradient updates shift probability mass onto unpenalized tokens (likelihood displacement).

## 4. Active-Recall Transfer Check
- **Scenario:** A self-driving planner is trained only on recorded human dashcam clips without ever testing its own steering trajectories in simulation; on the road, tiny steering errors push it onto the gravel shoulder where no human clips exist.
- **Question:** *Why did offline replay fail here, and what online loop fixes it?*
- **Strong answer:** Identifies offline distribution shift / missing off-policy support on the gravel shoulder, and prescribes online rollouts with live feedback (DAgger / online RL) on the planner's own visited states.
- **Common misconception:** Claims training longer on the exact same recorded center-lane clips will teach gravel recovery.
