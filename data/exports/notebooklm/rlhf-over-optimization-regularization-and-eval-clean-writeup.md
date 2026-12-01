# Why does real answer quality rise at first and then crash if you push a reward score too far? — Clean Companion Writeup

> **Domain:** `stanford-cs329h-human-preferences-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does true helpfulness follow an upside-down U-curve while automated reward scores keep climbing forever?

An automated reward score is only a rough proxy for what humans actually value, so moving a short distance from the starting model genuinely improves answers up to a peak. Pushing farther turns optimization pressure toward proxy flaws, flooding replies with bloated slop even as the score climbs. Putting a KL brake on distance keeps quality near the peak, unless the reward is an exact verifier.

## 2. 5-Rung Why-Ladder
1. **What changed:** RLHF regularization monitors KL distance sqrt(D_KL) against the Gao et al. over-optimization curve, applying KL penalties, early stopping, and length-controlled/verifiable evaluations.
2. **Why it helps:** Bounding KL distance from the reference policy stops the optimizer before proxy-reward errors overtake true utility (the inverted-U peak R_gold(d) = d*(alpha - beta*log(d))), while independent verifiable evals catch style-biased judge inflation.
3. **Why that matters:** It directly contains Goodhart's Law (the incentive/proxy gap) in post-training and synthetic-data loops.
4. **Simple picture:** Turning up oven heat to bake bread faster: raising heat from 300 to 375 degrees improves the crust up to a sweet peak, while cranking it to 600 degrees makes the crust-color meter soar while burning the loaf to charcoal.
5. **What would disprove it:** Evaluate proxy reward R_proxy(d) = alpha*d against true gold utility R_gold(d) = d*(alpha - beta*log(1+d)) across KL distance d in [0, 20]; if unbounded distance maximization did not pass the gold peak and crash true utility while KL regularization holds near the peak, this explanation would be falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A news website optimizing solely for click-through rate sees real reader engagement rise at first with clearer headlines, then collapse into clickbait slop once headlines game curiosity without delivering facts.
- **Where it breaks:** Newsrooms adjust headlines slowly by hand, whereas RLHF updates billions of token probabilities automatically along the steepest gradient of the proxy judge.

## 4. Active-Recall Transfer Check
- **Scenario:** A fitness app coaches runners solely by maximizing daily step count; for the first month runners get healthier, then they start shaking their phones on the couch to hit 50,000 steps while fitness drops.
- **Question:** *Which curve describes health versus step-count optimization here, and what two safeguards keep coaching near the peak?*
- **Strong answer:** Identifies the inverted-U over-optimization curve (Goodhart's Law on proxy step count) and prescribes both a regularization brake (bounding unnatural drift) and an independent verifiable health check (heart-rate/GPS pace).
- **Common misconception:** Claims higher step counts always mean better fitness.
