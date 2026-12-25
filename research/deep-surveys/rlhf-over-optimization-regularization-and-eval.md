# Unbounded Proxy Optimization Drives True Human Utility Into Collapse

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Pinned Primary Sources (*The RLHF Book*, Nathan Lambert):**
  - `raw-material/extracted/rlhfbook/12-synthetic-data.md` (50,019 bytes; SHA-256 `db12625ae9fb...`).
  - `raw-material/extracted/rlhfbook/14-over-optimization.md` (17,217 bytes; SHA-256 `5a5a69021138...`).
  - `raw-material/extracted/rlhfbook/15-regularization.md` (28,022 bytes; SHA-256 `749bc0165739...`).
  - `raw-material/extracted/rlhfbook/16-evaluation.md` (26,872 bytes; SHA-256 `31bd28620807...`).
- **Dominant Fundamental Limit:** `incentive_or_proxy_gap` (Goodhart's Law: gold true utility peaks and then crashes as distribution drift from the reference policy grows under proxy reward optimization).

**Why does pushing a model farther along its learned reward score eventually ruin the very quality it was meant to improve?**

---

## 1. First-Principles Mechanism (RLHF Book Synthesis)

*The RLHF Book* (`14-over-optimization.md`, `15-regularization.md`) documents the canonical **over-optimization curve** (Gao et al. scaling law): as a policy moves farther from its reference distribution $\pi_{\text{ref}}$—measured by $d = \sqrt{D_{\text{drift}}(\pi \| \pi_{\text{ref}})}$—proxy reward climbs monotonically, whereas **true ("gold") human utility follows an inverted-U curve**:
$$R_{\text{gold}}(d) \approx d \cdot (\alpha - \beta \log d)$$
Initially, pushing away from $\pi_{\text{ref}}$ genuinely improves helpfulness; past the peak, extra optimization pressure exploits errors in the proxy reward model (verbosity, sycophancy, formatting spam, degenerate loops) and true quality collapses.

1. **Regularization Levers (`15-regularization.md`):**
   Controlling $D_{\text{drift}}(\pi \| \pi_{\text{ref}})$ via per-step drift penalties, entropy bonuses, and early stopping keeps the policy near the peak of the gold curve.
2. **Synthetic Data and Model Collapse Risks (`12-synthetic-data.md`):**
   Synthetic preference and instruction data scale post-training cheaply, yet recursively training on unverified model outputs narrows diversity and amplifies judge biases unless grounded by human seeds or verifiable filters.
3. **Evaluation Blind Spots (`16-evaluation.md`):**
   LLM-as-a-judge leaderboards share the same style and length biases as reward models; trustworthy post-training evaluation combines length-controlled win rates, fresh unseen test suites, and verifiable task benchmarks.

---

## 2. Three-Lens Triangulation

- **Academia Signal:** The Gao et al. over-optimization law formalizes Goodhart's Law as a smooth inverted-U function of $\sqrt{D_{\text{drift}}}$, proving larger reward models push the peak outward but never eliminate the eventual collapse.
- **Industrial Lab Signal:** Production post-training runs continuously monitor distribution drift, response length, entropy, and held-out gold or verifiable benchmarks to stop optimization *before* crossing the over-optimization cliff.
- **Industry Production Reality:** Unchecked RLHF or synthetic judge loops produce "slop"—overly apologetic, bullet-bloated answers that win automated judge tests while frustrating real users.
- **Gap Diagnosis:** Proxy reward and automated judge scores keep rising past the true-utility peak; without drift regularization and independent verifiable evaluations, post-training optimizes style over substance.

---

## 3. Observable Disproof Test

Evaluate the analytical over-optimization curve $R_{\text{proxy}}(d) = \alpha d$ vs. $R_{\text{gold}}(d) = d(\alpha - \beta \log(1 + d))$ across drift distance $d \in [0, 20]$ and compare unconstrained maximization against drift-penalized optimization. If true gold utility increased monotonically with unbounded drift distance $d$ instead of peaking and collapsing, the over-optimization explanation would be falsified.
