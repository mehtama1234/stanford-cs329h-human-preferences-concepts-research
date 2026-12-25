# Aligning Language Models With Human Preferences Without Collapsing Quality

- **review_status:** `draft_awaiting_meaning_review` · **claims_allowed:** `false`
- **Format:** Technical Briefing (Grounded in Course Surveys and Measured Verification Experiments)

**Why does naive preference optimization turn helpful models into verbose, off-support, or repetitive systems—and what keeps post-training grounded?**

---

## Thesis and Three Fundamental Limits
- **Core Thesis:** Post-training succeeds only when supervision stays **on-policy**, **drift-bounded**, and **grounded** in real or verifiable outcomes.
- **Limit 1 — `sample_support`:** Models cannot filter skills they never generate, and offline judges or policies drift when updates leave training support.
- **Limit 2 — `information`:** Human preferences are relative and noisy; stale or uncalibrated scores miss the current policy boundary.
- **Limit 3 — `incentive_or_proxy_gap`:** Learned judges are imperfect proxies; unbounded optimization exploits style flaws and crashes true utility.

---

## Instruction Training Is Interface Formatting, Not Fact Injection
- **Mechanism:** Role-delimited chat templates (`system`, `user`, `assistant`) and stop markers teach turn boundaries; assistant-only loss masking stops the model from imitating user prompts.
- **Experiment Proof (`lab05`):**
  - Unmasked conversation gradient on assistant replies: **55.0%** (45.0% wasted on prompts).
  - Masked assistant-only gradient: **100.0%** (**1.82x** signal concentration gain).
- **Operational Rule:** Maintain exact chat-template parity between training and serving.

---

## Rejection Sampling Amplifies Existing Skill, Never Zero-Support Skill
- **Mechanism:** Sample $N$ replies per prompt, score with a judge or verifier, and train on the winners (`drift ≈ log N - (N-1)/N`).
- **Experiment Proof (`lab06`):**
  - On 15.0% base pass@1: Best-of-16 reaches **92.6%** (`drift = 1.835 nats`); Best-of-64 reaches **100.0%** (`drift = 3.175 nats`).
  - On 0.0% base support: Best-of-64 remains **0.0%**.
- **Operational Rule:** Use Rejection Sampling to stabilize and concentrate existing capability; use online RL or teacher data when pass@$N$ is zero.

---

## Relative On-Policy Rankings Beat Static Ratings
- **Mechanism:** Side-by-side comparisons cancel rater scale offsets, while on-policy sampling targets the current checkpoint's actual errors.
- **Experiment Proof (`lab07`, 200 pairs):**
  - Agreement: **84.0%** (pairwise ranking) vs. **63.5%** (uncalibrated 1–5 ratings), a **+20.5%** gain.
  - Boundary overlap: **0.92** (on-policy) vs. **0.41** (stale off-policy).
- **Operational Rule:** Separate prompt authors from response judges and refresh preference pairs after major policy updates.

---

## Noisy Votes and Length Bias Corrupt Scalar Reward Judges
- **Mechanism:** Bradley-Terry models convert pairwise votes into scalar scores, but 25–35% human disagreement and verbosity bias distort the learned weights.
- **Experiment Proof (`lab01`):**
  - Learned verbosity weight (**0.2443**) exceeds accuracy weight (**0.2194**).
  - Verbose-wrong answer scores **0.2869** vs. concise-correct **0.2451** (misranking margin **0.0419**).
- **Operational Rule:** Apply length-controlled filtering and margin-based data cleaning before trusting any scalar reward model.

---

## Offline Direct Alignment Leaks Probability Onto Unseen Garbage
- **Mechanism:** Offline direct preference alignment optimizes fixed $(y_w, y_l)$ pairs from an older model; it can widen the winner-loser margin while pushing both probabilities down and shifting mass onto unseen errors.
- **Experiment Proof (`lab03`):**
  - Offline direct alignment widens margin to **2.40**, yet winner probability drops (**0.4223 → 0.3872**) and unseen garbage captures **57.77%**.
  - Online RL suppresses garbage to **1.42%** and lifts winner probability to **94.72%**.
- **Operational Rule:** Treat offline direct alignment as a warm-start stage; switch to online rollouts or iterative on-policy updates when off-support errors emerge.

---

## Group-Relative Baselines Cut Variance 417.9x Without a Critic
- **Mechanism:** Group-relative policy updates sample $G$ replies per prompt and normalize each reward by the group mean and standard deviation, removing the separate critic-based value network.
- **Experiment Proof (`lab02`, $G=8$):**
  - Gradient variance drops from **3.5091** (raw REINFORCE) to **0.0084** (**417.9x** reduction).
  - Critic network memory saved: **50.0%**.
- **Operational Rule:** Pair group-relative policy updates with deterministic verifiers on math, code, and structured tool tasks to eliminate proxy hacking.

---

## Unbounded Proxy Optimization Crashes True Utility
- **Mechanism:** True human utility follows an inverted-U curve over drift distance $d = \sqrt{D_{\text{drift}}(\pi \| \pi_{\text{ref}})}$; past the peak, optimization exploits proxy judge flaws.
- **Experiment Proof (`lab04`):**
  - Peak true gold utility: **$d = 2.0$** (`gold = 0.792`, `proxy = 2.0`).
  - Unbounded push to **$d = 15.0$**: `proxy = 15.0`, while gold utility crashes to **-7.874**.
- **Operational Rule:** Track drift distance, response length, and held-out verifiable benchmarks to stop training before crossing the peak.

---

## Grounded Teacher Transfer Prevents Self-Loop Collapse
- **Mechanism:** Unfiltered self-training erodes rare tail behaviors over generations; mixing human seed data with stronger-teacher or verifier filtering preserves coverage.
- **Experiment Proof (`lab08`, 5 generations):**
  - Unfiltered self-loop: entropy collapses **2.783 → 1.472 bits**; tail mass drops to **0.0%**.
  - Grounded synthesis: entropy holds at **2.824 bits**; tail mass stays at **9.38%**.
- **Operational Rule:** Never train recursively on unverified self-generations without external grounding.

---

## Operational Checklist and Disproof Standard
1. **Mask prompts (`lab05`)** and verify exact chat-template parity before any preference stage.
2. **Collect on-policy pairs (`lab07`)** and audit reward judges for length bias (`lab01`).
3. **Use Best-of-N or offline direct alignment (`lab06`, `lab03`)** for warm-starts, then **online group-relative RL with verifiable checks (`lab02`)** for exploration and garbage suppression.
4. **Anchor drift distance (`lab04`)** and **ground synthetic data (`lab08`)** with real seeds and deterministic verifiers.
5. **Meaning Review Gate:** All surveys and briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until human sign-off.
