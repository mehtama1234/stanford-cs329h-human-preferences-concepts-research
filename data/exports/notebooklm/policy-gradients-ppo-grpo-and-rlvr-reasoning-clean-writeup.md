# Why can comparing eight tries on the same question replace a whole second critic model? — Clean Companion Writeup

> **Domain:** `stanford-cs329h-human-preferences-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does grading a group of attempts against each other cut training noise and memory in half compared to training a separate value judge?

Standard reinforcement learning keeps a giant second critic model in memory just to guess how hard each question is. Generating eight tries on the same question and comparing each try against the group average removes that critic completely and cuts memory in half. Pairing group comparison with an exact checker builds genuine reasoning, unless questions are so hard that all eight tries fail.

## 2. 5-Rung Why-Ladder
1. **What changed:** GRPO / RLOO replaces PPO's learned critic network with a prompt-grouped empirical baseline across G parallel rollouts, paired with verifiable outcome checkers (RLVR).
2. **Why it helps:** Subtracting the prompt-group mean reward cancels question-difficulty variance without training or storing a separate critic model, while exact checkers (math/code verifiers) eliminate style-based reward hacking.
3. **Why that matters:** It removes both critic memory/instability overhead and learned-proxy loopholes on verifiable reasoning tasks.
4. **Simple picture:** Instead of hiring a full-time handicap predictor to guess how tough every trivia question is, you ask eight teammates to answer the same question and reward whoever beats the group's average score on the official answer key.
5. **What would disprove it:** Compare policy-gradient variance on a multi-prompt verifiable task under raw REINFORCE (no baseline) versus prompt-grouped GRPO/RLOO (G=8 rollouts); if subtracting the group mean did not slash gradient variance sharply without a critic network, this explanation would be falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** Grading a golf tournament against the day's field average on the same windy course instead of relying on an imperfect weather-handicap formula.
- **Where it breaks:** Golf scores are single numbers, whereas LLM GRPO broadcasts one final outcome advantage back across hundreds or thousands of generated reasoning tokens.

## 4. Active-Recall Transfer Check
- **Scenario:** A sales team runs A/B tests across 50 cities with wildly different baseline demand; rewarding reps on raw sales volume creates chaotic bonuses until managers score each rep relative to peers in the same city.
- **Question:** *Why does comparing peers inside the same city stabilize learning without building a city-demand forecasting model, and when does it fail?*
- **Strong answer:** Connects same-city peer averaging to prompt-group variance reduction (critic-free baseline) and identifies the failure mode when all peers in a city get identical scores (zero variance).
- **Common misconception:** Claims raw volume without a baseline gives the exact same signal-to-noise ratio.
