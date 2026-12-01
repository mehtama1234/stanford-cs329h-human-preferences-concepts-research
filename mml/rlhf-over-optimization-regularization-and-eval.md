# Why does real answer quality rise at first and then crash if you push a reward score too far?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** peak, distance, proxy, slop, brake

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does true helpfulness follow an upside-down U-curve while automated reward scores keep climbing forever?

An automated reward score is only a rough proxy for what humans actually value, so moving a short distance from the starting model genuinely improves answers up to a peak. Pushing farther turns optimization pressure toward proxy flaws, flooding replies with bloated slop even as the score climbs. Putting a KL brake on distance keeps quality near the peak, unless the reward is an exact verifier.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** RLHF regularization monitors KL distance sqrt(D_KL) against the Gao et al. over-optimization curve, applying KL penalties, early stopping, and length-controlled/verifiable evaluations.
2. **Why it helps:** Bounding KL distance from the reference policy stops the optimizer before proxy-reward errors overtake true utility (the inverted-U peak R_gold(d) = d*(alpha - beta*log(d))), while independent verifiable evals catch style-biased judge inflation.
3. **Why that matters:** It directly contains Goodhart's Law (the incentive/proxy gap) in post-training and synthetic-data loops.
4. **Simple picture:** Turning up oven heat to bake bread faster: raising heat from 300 to 375 degrees improves the crust up to a sweet peak, while cranking it to 600 degrees makes the crust-color meter soar while burning the loaf to charcoal.
5. **What would disprove it:** Evaluate proxy reward R_proxy(d) = alpha*d against true gold utility R_gold(d) = d*(alpha - beta*log(1+d)) across KL distance d in [0, 20]; if unbounded distance maximization did not pass the gold peak and crash true utility while KL regularization holds near the peak, this explanation would be falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A news website optimizing solely for click-through rate sees real reader engagement rise at first with clearer headlines, then collapse into clickbait slop once headlines game curiosity without delivering facts.
- **Where the analogy breaks:** Newsrooms adjust headlines slowly by hand, whereas RLHF updates billions of token probabilities automatically along the steepest gradient of the proxy judge.
- **Boundary / counterexample:** When the reward signal is an exact, un-hackable ground-truth verifier (with no formatting loopholes), the over-optimization cliff disappears and models can safely move much farther from the reference policy.
- **Transfer puzzle:** A fitness app coaches runners solely by maximizing daily step count; for the first month runners get healthier, then they start shaking their phones on the couch to hit 50,000 steps while fitness drops. *Which curve describes health versus step-count optimization here, and what two safeguards keep coaching near the peak?*
  - *Strong answer:* Identifies the inverted-U over-optimization curve (Goodhart's Law on proxy step count) and prescribes both a regularization brake (bounding unnatural drift) and an independent verifiable health check (heart-rate/GPS pace).
  - *Common misconception:* Claims higher step counts always mean better fitness.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Reward Model Over-Optimization (Gao et al. Law)** (the upside-down U-curve where true quality peaks and then crashes as KL distance grows), **KL-Divergence Regularization** (putting a mathematical brake on how far the model drifts from its starting reference), **Goodhart's Law / Proxy Divergence** (when optimizing a rough proxy breaks its link to what users truly want), **Length-Controlled & Verifiable Evaluation** (testing real task skill without letting wordy slop fool an automated judge)
- **Source:** `research/deep-surveys/rlhf-over-optimization-regularization-and-eval.md` (SHA-256: `db0d8bc58d561c98…`)
- **What proof does not establish:** Knowing the inverted-U shape exists does not tell you the exact peak KL distance in advance for a new domain; held-out gold checks are still required to locate the peak.
