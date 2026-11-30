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
