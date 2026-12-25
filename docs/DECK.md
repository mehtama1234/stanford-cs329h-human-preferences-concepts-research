# Aligning Language Models With Human Preferences Without Collapsing Quality

- **review_status:** `draft_awaiting_meaning_review` · **claims_allowed:** `false`
- **Format:** Canonical 10-Slide Technical Briefing (Grounded in 8 Deep Surveys and 8 Verification Labs)

**Why does naive preference optimization turn helpful models into verbose, off-support, or repetitive systems—and what keeps post-training grounded?**

---

## Slide 1: Thesis and Three Fundamental Limits
- **Core Thesis:** Post-training succeeds only when supervision stays **on-policy**, **KL-bounded**, and **grounded** in real or verifiable outcomes.
- **Limit 1 — `sample_support`:** Models cannot filter skills they never generate, and offline judges or policies drift when updates leave training support.
- **Limit 2 — `information`:** Human preferences are relative and noisy; stale or uncalibrated scores miss the current policy boundary.
- **Limit 3 — `incentive_or_proxy_gap`:** Learned judges are imperfect proxies; unbounded optimization exploits style flaws and crashes true utility.

---

## Slide 2: Instruction Training Is Interface Formatting, Not Fact Injection
- **Mechanism:** Role-delimited chat templates (`system`, `user`, `assistant`) and stop markers teach turn boundaries; assistant-only loss masking stops the model from imitating user prompts.
- **Lab Proof (`lab05`):**
  - Unmasked conversation gradient on assistant replies: **55.0%** (45.0% wasted on prompts).
  - Masked assistant-only gradient: **100.0%** (**1.82x** signal concentration gain).
- **Operational Rule:** Maintain exact chat-template parity between training and serving.

---

## Slide 3: Rejection Sampling Amplifies Existing Skill, Never Zero-Support Skill
- **Mechanism:** Sample $N$ replies per prompt, score with a judge or verifier, and train on the winners (`KL ≈ log N - (N-1)/N`).
- **Lab Proof (`lab06`):**
  - On 15.0% base pass@1: Best-of-16 reaches **92.6%** (`KL = 1.835 nats`); Best-of-64 reaches **100.0%** (`KL = 3.175 nats`).
  - On 0.0% base support: Best-of-64 remains **0.0%**.
- **Operational Rule:** Use Rejection Sampling to stabilize and concentrate existing capability; use online RL or teacher data when pass@$N$ is zero.

---

## Slide 4: Relative On-Policy Rankings Beat Static Ratings
- **Mechanism:** Side-by-side comparisons cancel rater scale offsets, while on-policy sampling targets the current checkpoint's actual errors.
- **Lab Proof (`lab07`, 200 pairs):**
  - Agreement: **84.0%** (pairwise ranking) vs. **63.5%** (uncalibrated 1–5 ratings), a **+20.5%** gain.
  - Boundary overlap: **0.92** (on-policy) vs. **0.41** (stale off-policy).
- **Operational Rule:** Separate prompt authors from response judges and refresh preference pairs after major policy updates.

---

## Slide 5: Noisy Votes and Length Bias Corrupt Scalar Reward Judges
- **Mechanism:** Bradley-Terry models convert pairwise votes into scalar scores, but 25–35% human disagreement and verbosity bias distort the learned weights.
- **Lab Proof (`lab01`):**
  - Learned verbosity weight (**0.2443**) exceeds accuracy weight (**0.2194**).
  - Verbose-wrong answer scores **0.2869** vs. concise-correct **0.2451** (misranking margin **0.0419**).
- **Operational Rule:** Apply length-controlled filtering and margin-based data cleaning before trusting any scalar reward model.

---

## Slide 6: Offline DPO Leaks Probability Onto Unseen Garbage
- **Mechanism:** Offline DPO optimizes fixed $(y_w, y_l)$ pairs from an older model; it can widen the winner-loser margin while pushing both probabilities down and shifting mass onto unseen errors.
- **Lab Proof (`lab03`):**
  - Offline DPO widens margin to **2.40**, yet winner probability drops (**0.4223 → 0.3872**) and unseen garbage captures **57.77%**.
  - Online RL suppresses garbage to **1.42%** and lifts winner probability to **94.72%**.
- **Operational Rule:** Treat offline DPO as a warm-start stage; switch to online rollouts or iterative on-policy updates when off-support errors emerge.

---

## Slide 7: Group-Relative Baselines Cut Variance 417.9x Without a Critic
- **Mechanism:** GRPO samples $G$ replies per prompt and normalizes each reward by the group mean and standard deviation, removing the separate PPO critic network.
- **Lab Proof (`lab02`, $G=8$):**
  - Gradient variance drops from **3.5091** (raw REINFORCE) to **0.0084** (**417.9x** reduction).
  - Critic network memory saved: **50.0%**.
- **Operational Rule:** Pair GRPO with deterministic verifiers (RLVR) on math, code, and structured tool tasks to eliminate proxy hacking.

---

## Slide 8: Unbounded Proxy Optimization Crashes True Utility
- **Mechanism:** True human utility follows an inverted-U curve over KL distance $d = \sqrt{D_{\text{KL}}(\pi \| \pi_{\text{ref}})}$; past the peak, optimization exploits proxy judge flaws.
- **Lab Proof (`lab04`):**
  - Peak true gold utility: **$d = 2.0$** (`gold = 0.792`, `proxy = 2.0`).
  - Unbounded push to **$d = 15.0$**: `proxy = 15.0`, while gold utility crashes to **-7.874**.
- **Operational Rule:** Track KL distance, response length, and held-out verifiable benchmarks to stop training before crossing the peak.

---

## Slide 9: Grounded Teacher Transfer Prevents Self-Loop Collapse
- **Mechanism:** Unfiltered self-training erodes rare tail behaviors over generations; mixing human seed data with stronger-teacher or verifier filtering preserves coverage.
- **Lab Proof (`lab08`, 5 generations):**
  - Unfiltered self-loop: entropy collapses **2.783 → 1.472 bits**; tail mass drops to **0.0%**.
  - Grounded synthesis: entropy holds at **2.824 bits**; tail mass stays at **9.38%**.
- **Operational Rule:** Never train recursively on unverified self-generations without external grounding.

---

## Slide 10: Operational Checklist and Disproof Standard
1. **Mask prompts (`lab05`)** and verify exact chat-template parity before any preference stage.
2. **Collect on-policy pairs (`lab07`)** and audit reward judges for length bias (`lab01`).
3. **Use Best-of-N or offline DPO (`lab06`, `lab03`)** for warm-starts, then **online GRPO/RLVR (`lab02`)** for exploration and garbage suppression.
4. **Anchor KL distance (`lab04`)** and **ground synthetic data (`lab08`)** with real seeds and deterministic verifiers.
5. **Meaning Review Gate:** All 8 surveys and briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until human sign-off.
