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
