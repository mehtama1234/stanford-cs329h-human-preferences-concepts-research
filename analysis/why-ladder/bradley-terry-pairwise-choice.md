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
