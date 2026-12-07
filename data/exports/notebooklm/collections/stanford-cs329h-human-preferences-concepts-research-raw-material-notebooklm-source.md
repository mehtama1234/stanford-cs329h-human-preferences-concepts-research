# stanford-cs329h-human-preferences-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 24

## Source: `raw-material/auto-ingested/https-rlhfbook-com.txt`

SOURCE_URL: https://rlhfbook.com/

--> Reinforcement Learning from Human Feedback --> RLHF Book: Reinforcement Learning from Human Feedback and LLM Post-Training Reinforcement Learning from Human Feedback A short introduction to RLHF and post-training focused on language models. Nathan Lambert Abstract Reinforcement learning from human feedback (RLHF) has become a crucial tool to build the latest machine learning systems at scale. The field grew around the core methods of RLHF into today’s broader suite of post-training techniques. In this book, we give a comprehensive introduction to the core methods for post-training models for people with some level of quantitative background, organized around the canonical RLHF recipe. The book starts with what RLHF does and why it was created, with seminal technical milestones in its young history and a primer on reinforcement learning context needed to understand the book. The core of the book details every optimization stage in using RLHF, from starting with instruction tuning to training a reward model and finally all of rejection sampling, reinforcement learning, on-policy distillation, and direct alignment algorithms. The book also discusses broader topics, such as the origins of RLHF – both in recent literature and in a convergence of disparate fields of science in economics, philosophy, and optimal control. The book concludes with advanced topics – understudied or emerging research questions in synthetic data, tool-use, character training, and evaluation – and open questions for the field. The book is released with a variety of companion resources, including a codebase , a library to compare model completions from within post-training stages, and an educational course , to be a one-stop shop for learning all foundational concepts for post-training language models. Web Version vs. Physical Book (Errata Fixes) This section tracks differences between the web version and the physical book, initially published in July 2026. A check mark &#10003; identifies existing web corrections carried into the first reprint, October 2026 ( summary of changes sent to the editorial team ). A dashed-outline check &#10003; means some changes were addressed; others were omitted for complexity. I am considering a second edition in a few years with the more substantive changes and updates to rebrand it as a post-training book, rather than a RLHF book, so feel free to encourage me to do that. Content additions and fixes: Added a subsection on score centering, a recent method for removing the drift caused by training-inference mismatch (Chapter 6) &mdash; #538 . Expanded the canonical training recipes with MOPD and agentic post-training examples, plus new pipeline figures (Chapter 3) &mdash; #529 . Added a short subsection on agentic evaluation (Chapter 16) &mdash; #492 . Clarified the history of outcome reward models, fixed some loose language, and reorganized the reward modeling chapter (Chapter 5) &mdash; #516 . &#10003; Cleaned up RL notation, especially the trajectory sampling distribution and time indexing (Chapter 6) &mdash; #466 . &#10003; Expanded the on-policy distillation section, particularly more on self-distillation and OPSD (Chapter 12) &mdash; #439 . Organizational improvements: Renamed Chapter 12 to "Synthetic Data &amp; Distillation" &mdash; #469 . &#10003; Reordered the regularization chapter for better flow (Chapter 15) &mdash; #486 . Typos and minor fixes: Added an extra line to the Bradley-Terry reward model loss derivation (Chapter 5) &mdash; #465 . Fixed the description of the reference model in the policy ratio (Chapter 6) &mdash; #488 . &#10003; Cleaned up assorted typos and minor wording issues &mdash; #495 . &#10003; Corrected CritiqueLLM naming, the wording about prompts with pairwise completions, and bibliography source typos &mdash; #526 . &#10003; Fixed "true object" to "true objective" and "related models" to "related methods" in the introduction &mdash; #530 . &#10003; RLHF Book Ecosystem Welcome to the Course Book overview & course introduction Watch Run the code A codebase for the algorithms in this book Code Example RLHF'd model completions Compare model completions at post-training stages View Join the Community Discuss the book on Discord Join Community Translations Unofficial translations maintained by readers, independent of the official print editions 简体中文 (Simplified Chinese) · jweihe 简体中文 (Simplified Chinese) · around133 Acknowledgements I would like to t

## Source: `raw-material/extracted/rlhfbook/01-introduction.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "Home"
prev-url: "https://rlhfbook.com/"
page-title: Introduction
search-title: "Chapter 1: Introduction"
meta-description: "A first-principles introduction to RLHF, what it changes in language models, and how it became part of modern post-training."
next-chapter: "A Tiny History of RLHF"
next-url: "02-related-works"
lectures:
  - video: "https://www.youtube.com/watch?v=MMDNaeIFVy8&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=2"
    label: "Lecture 0: Prerequisites"
  - video: "https://www.youtube.com/watch?v=o6l6tJQgUg4&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=2"
    label: "Lecture 1: Overview (Chapters 1–3)"
---

# Introduction

Reinforcement learning from human feedback (RLHF) is a technique used to incorporate human information into AI systems.
RLHF emerged primarily as a method to solve hard-to-specify problems.
With systems that are designed to be used by humans directly, such problems emerge all the time due to the often inexpressible nature of an individual's preferences. This encompasses every domain of content and interaction with a digital system.
RLHF's early applications were often in control problems and other traditional domains for reinforcement learning (RL), where the goal is to optimize a specific behavior to solve a task.
The core idea to start the field of RLHF was, "Can we solve hard problems only with basic preference signals guiding the optimization process?"
RLHF became most known through the release of ChatGPT and the subsequent rapid development of large language models (LLMs) and other foundation models.

## RLHF in Three Steps

The basic pipeline for RLHF involves three steps.
First, a language model that can follow user questions must be trained (see Chapter 4).
Second, human preference data must be collected for the training of a reward model of human preferences (see Chapter 5).
Finally, the language model can be optimized with an RL optimizer of choice, by sampling generations and rating them with respect to the reward model (see Chapters 3 and 6).
This book details key decisions and basic implementation examples for each step in this process.

RLHF has been applied to many domains successfully, with complexity increasing as the techniques have matured.
Early breakthrough experiments with RLHF were applied to deep reinforcement learning [@christiano2017deep], summarization [@stiennon2020learning], following instructions [@ouyang2022training], parsing web information for question-answering [@nakano2021webgpt], and "alignment" [@bai2022training].
A summary of the early RLHF recipes is shown below in @fig:rlhf-basic.

![A rendition of the early, three stage RLHF process with SFT, a reward model, and then optimization.](images/rlhf-basic.png){#fig:rlhf-basic}

In modern language model training, RLHF is one component of post-training. 
Post-training is a more complete set of techniques and best practices to make language models more useful for downstream tasks [@lambert2024t].
Post-training can be summarized as a many-stage training process using three optimization methods:

1. Instruction / Supervised Fine-tuning (IFT/SFT), where we teach formatting and form the base of instruction-following abilities. This is largely about learning *features* in language.
2. Preference Fine-tuning (PreFT), where we align to human preferences via RLHF and related methods (and get a smaller bump in capabilities at the same time). This is largely about *style* of language and subtle human preferences that are hard to quantify.
3. Reinforcement Learning with Verifiable Rewards (RLVR), the newest type of post-training that boosts performance on verifiable domains with more RL training.

RLHF lives within and dominates the second area, **preference fine-tuning**, which has more complexity than instruction tuning because it often involves proxy reward models of the true objective and noisier data.
At the same time, RLHF is far more established than the other popular RL method for language models, reinforcement learning with verifiable rewards. 
For that reason, this book focuses on preference learning, but in order to completely grasp the role of RLHF, one needs to use these other training stages, so they are also explained in detail.

As we consider the space of optio

## Source: `raw-material/extracted/rlhfbook/02-related-works.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "Introduction"
prev-url: "01-introduction"
page-title: A Tiny History of RLHF
search-title: "Chapter 2: A Tiny History of RLHF"
meta-description: "Key papers and historical milestones behind RLHF, reward modeling, preference learning, and post-training language models."
next-chapter: "Training Overview"
next-url: "03-training-overview"
lectures:
  - video: "https://www.youtube.com/watch?v=MMDNaeIFVy8&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=2"
    label: "Lecture 0: Prerequisites"
  - video: "https://www.youtube.com/watch?v=o6l6tJQgUg4&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=2"
    label: "Lecture 1: Overview (Chapters 1–3)"
---

# A Tiny History of RLHF

RLHF and its related methods are very new.
We highlight history to show how recently the procedures were formalized, and how much of this documentation is in the academic literature.
With this, we want to emphasize that RLHF is very rapidly evolving, so the chapter sets the stage for a book that will express uncertainty over certain methods and an expectation that some details can change around a few, core practices.
Otherwise, the papers and methods listed here showcase why many pieces of the RLHF pipeline are what they are, as some of the seminal papers were for applications totally distinct from modern language models.

In this chapter we detail the key papers and projects that got the RLHF field to where it is today.
This is not intended to be a comprehensive review of RLHF and the related fields, but rather a starting point and retelling of how we got to today.
It is intentionally focused on recent work that led to ChatGPT.
There is substantial further work in the RL literature on learning from preferences [@wirth2017survey]. 
For a more exhaustive list, you should use a proper survey paper [@kaufmann2023survey], [@casper2023open].

![Timeline of key developments in RLHF discussed in this chapter, from early work on RL from preferences through the adoption of RLHF in large language models.](images/rlhf_timeline.png){#fig:rlhf_timeline data-dark-src="images/rlhf_timeline-dark.png"}

## Origins to 2018: RL on Preferences

The field has recently been popularized with the growth of Deep Reinforcement Learning and has grown into a broader study of the applications of LLMs from many large technology companies.
Still, many of the techniques used today are deeply related to core techniques from early literature on RL from preferences.

One of the first papers with an approach similar to modern RLHF was *TAMER*. 
*TAMER: Training an Agent Manually via Evaluative Reinforcement* proposed an approach in which humans iteratively scored an agent’s actions to learn a reward model, which was used to learn the action policy [@knox2008tamer]. 
Other work, concurrently or soon after, proposed an actor-critic algorithm, COACH, where human feedback (both positive and negative) is used to tune the advantage function [@macglashan2017interactive].

The primary reference, Christiano et al. 2017, is an application of RLHF applied to preferences between trajectories of agents within Atari games [@christiano2017deep]. 
This work introducing RLHF followed soon after DeepMind's seminal work in reinforcement learning on Deep Q-Networks (DQN), which showed that RL agents can solve popular video games learning from scratch. 
The work shows that humans choosing between trajectories can be more effective in some domains than directly interacting with the environment. This uses some clever conditions, but is impressive nonetheless.

![The core RLHF loop from Christiano et al. (2017): the reward predictor is trained asynchronously from comparisons of trajectory segments, and the agent maximizes predicted reward.](images/rlhf_schematic.png){#fig:rlhf_schematic width=66% data-dark-src="images/rlhf_schematic-dark.png"}

This method was expanded upon with more direct reward modeling [@ibarz2018reward] and the adoption of deep learning within early RLHF work was capped by an extension to TAMER with neural network models just one year later [@warnell2018deep].

This era began to transition, as reward models as a general notion were proposed as a method for studying alignment, rather than just a tool for solving RL problems [@leike2018scalable].

## 2019 to 

## Source: `raw-material/extracted/rlhfbook/03-training-overview.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "A Tiny History of RLHF"
prev-url: "02-related-works"
page-title: Training Overview
search-title: "Chapter 3: Training Overview"
meta-description: "A high-level map of modern post-training recipes, including instruction tuning, RLHF, RLVR, and direct alignment methods."
next-chapter: "Instruction Fine-Tuning"
next-url: "04-instruction-tuning"
lectures:
  - video: "https://www.youtube.com/watch?v=MMDNaeIFVy8&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=2"
    label: "Lecture 0: Prerequisites"
  - video: "https://www.youtube.com/watch?v=o6l6tJQgUg4&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=2"
    label: "Lecture 1: Overview (Chapters 1–3)"
---

# Training Overview

In this chapter we provide a cursory overview of RLHF training, before getting into the specifics later in the book.
RLHF, while optimizing a simple loss function, involves training multiple, different AI models in sequence and then linking them together in a complex, online optimization.

Here, we introduce the core objective of RLHF, which is optimizing a proxy reward for human preferences with a distance-based regularizer (along with showing how it relates to classical RL problems).
Then we showcase canonical recipes which use RLHF to create leading models to show how RLHF fits in with the rest of post-training methods.
These example recipes will serve as references for later in the book, where we describe different optimization choices you have when doing RLHF, and we will point back to how different key models used different steps in training.

## Problem Formulation

The optimization of reinforcement learning from human feedback (RLHF) builds on top of the standard RL setup.
In RL, an agent takes actions $a_t$ sampled from a policy $\pi(a_t\mid s_t)$ given the state of the environment $s_t$ to maximize reward $r(s_t,a_t)$ [@sutton2018reinforcement].
A policy is a function that maps each state to a probability distribution over actions.
The early policies that evolved into modern literature on RLHF were in what is called deep reinforcement learning -- when a neural network is used to learn said function.
Traditionally, the environment evolves according to transition (dynamics) $p(s_{t+1}\mid s_t, a_t)$ with an initial state distribution $\rho_0(s_0)$.
Together, the policy and dynamics induce a trajectory distribution.
A trajectory's overall probability is the product of the initial state probability, every action choice the policy makes, and every state transition the environment produces:

$$p_{\pi}(\tau)=\rho_0(s_0)\prod_{t=0}^{T-1}\pi(a_t\mid s_t)\,p(s_{t+1}\mid s_t,a_t).$$ {#eq:rl_dynam}

Across a finite episode with horizon $T$, the goal of an RL agent is to solve the following optimization, where $\gamma$ is a discount factor from 0 to 1 that balances the desirability of near-term versus future rewards:

$$\max_\pi \; \mathbb{E}_{\tau \sim p_{\pi}} \left[ \sum_{t=0}^{T-1} \gamma^t r(s_t, a_t) \right].$$ {#eq:rl_opt}

The expected return for a given policy is often denoted $J(\pi)$, with the optimal value written $J^* = \max_\pi J(\pi)$.

For continuing tasks, one often takes $T\to\infty$ and relies on discounting ($\gamma<1$) to keep the objective well-defined.
Multiple methods for optimizing this expression are discussed in Chapter 6.

![Standard RL loop](images/rl.png){#fig:rl width=320px .center data-dark-src="images/rl-dark.png"}

A standard illustration of the RL loop is shown in @fig:rl (compare this to the RLHF loop in @fig:rlhf).

### A Simple Example: The Thermostat {#example-rl-thermostat}

To build a basic intuition for what RL does, consider a thermostat trying to keep a room at a target temperature of 70$^\circ$F.
In RL, the agent starts with no knowledge of the task and must discover a good policy through trial and error.
The thermostat example has the following components (see @fig:thermostat-equation for how each maps to the trajectory distribution in @eq:rl_dynam):

- **State ($s_t$)**: the current room temperature, e.g. 65$^\circ$F.
- **Action ($a_t$)**: turn the heater on or off.
- **Reward ($r$)**: +1 when the temperature is within 2$^\circ$ of the target, 0 otherwise.
- **Policy ($\pi$)**: the rule that decides whether to turn the heater on or off given the current temperature. Here is 

## Source: `raw-material/extracted/rlhfbook/04-instruction-tuning.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "Training Overview"
prev-url: "03-training-overview"
page-title: Instruction Fine-Tuning
search-title: "Chapter 4: Instruction Fine-Tuning"
meta-description: "How instruction tuning turns base language models into usable assistants and sets up later RLHF and post-training stages."
next-chapter: "Reward Modeling"
next-url: "05-reward-models"
lectures:
  - video: "https://www.youtube.com/watch?v=4gIwiSPmQkU&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=3"
    label: "Lecture 2: IFT, Reward Modeling, Rejection Sampling (Chap. 4, 5, & 9)"
---

# Instruction Fine-Tuning

Early large pretrained language models were trained with a next-token prediction objective and, by default, did not come with an explicit interface for following instructions.
Around the release of GPT-3 [@brown2020language], prompting and in-context learning became a widely used way to adapt a single model to many tasks (though task-specific fine-tuning remained common), by showing examples in-context and asking the model to complete a similar task.
A practical next step was instruction fine-tuning, which teaches the model to respond in an instruction-response format rather than just continuing text.
For example, given the prompt "What is the capital of France?", a base model might continue with "What is the capital of Germany? What is the capital of Italy?..." — simply extending the pattern of questions — while an instruction-tuned model would respond with "The capital of France is Paris."

Instruction fine-tuning took off when two lines of work converged.
First, NLP shifted from bespoke fine-tuning task setups to a unified "text-to-text" or instruction framing, which made it straightforward to standardize diverse datasets and train a single model across many tasks.
Prominent examples of unifying the framework for tasks include *Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer* (T5 models) [@raffel2020exploring], *Finetuned Language Models Are Zero-Shot Learners* (FLAN dataset) [@wei2021finetuned], *Multitask Prompted Training Enables Zero-Shot Task Generalization* (T0 models) [@sanh2021multitask], and *Cross-Task Generalization via Natural Language Crowdsourcing Instructions* (Natural Instructions dataset) [@mishra2021cross].
Second, scaling pretrained LMs and the rise of prompting/in-context learning showed that a single model could generalize across tasks, but that generalization becomes far more reliable when the model is explicitly trained on instruction-response examples.
Together, these trends led to an era of fine-tuning pretrained language models on large collections of instructions—what is now commonly called instruction fine-tuning (IFT), or supervised fine-tuning (SFT), in which training general models became accessible to wider audiences.

Since its discovery, instruction fine-tuning, also called colloquially just *instruction tuning*, has matured and is standard practice across many language modeling pipelines.
At its core, IFT is the simplest method for adapting language models to a desired task distribution.
It serves as the foundation for RLHF by preparing the model for a format of instructions that is known as question-answering, and it is the first tool used by those attempting to apply modern techniques to new domains.
Without a basic level of instruction-following abilities, most of the pipelines we discuss in this book—from preference data collection to online RLHF optimization—cannot be performed.

Instruction fine-tuning generally is covered extensively elsewhere and is supervised learning at its core, so this chapter focuses on the practical details that matter most for RLHF practitioners: how training data is formatted and structured.
Decisions on data and formatting are directly leveraged in the later training stages to create a common language for the model to absorb post-training data.

## Chat Templates and the Structure of Instructions

The post-training process begins with defining a pattern to format user queries so that they are easily readable by a language model that processes information through a tokenizer.
When using a pretrained language model, the prompting is quite simple. The model only knows a few tokens: a beginning-of-sequence token (e.g., 

## Source: `raw-material/extracted/rlhfbook/05-reward-models.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "Instruction Fine-Tuning"
prev-url: "04-instruction-tuning"
page-title: Reward Modeling
search-title: "Chapter 5: Reward Modeling"
meta-description: "How reward models are trained from preference data and used as the learned objective in RLHF post-training pipelines."
next-chapter: "Reinforcement Learning"
next-url: "06-policy-gradients"
lectures:
  - video: "https://www.youtube.com/watch?v=4gIwiSPmQkU&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=3"
    label: "Lecture 2: IFT, Reward Modeling, Rejection Sampling (Chap. 4, 5, & 9)"
---

# Reward Modeling

Reward models are core to the modern approach to RLHF by being where the complex human preferences are learned. 
They are what enable our models to learn from hard-to-specify signals.
They compress complex features in the data into a representation that can be used in downstream training -- a sort of magic that once again shows the complex capacity of modern deep learning.
These models act as proxy objectives for the core optimization, as studied in the following chapters.
As shown in @fig:rm-role-in-rlhf, the reward model plays a role like the standard RL environment, providing the learning signal for the agent, but unlike a fixed environment, we get to learn it from human preferences.

Reward models have historically been used extensively in reinforcement learning research as a proxy for environment rewards [@sutton2018reinforcement].
Reward models were proposed, in their modern form, as a tool for studying the value alignment problem [@leike2018scalable].
These models tend to take in some sort of input and output a single scalar value of reward. 
This reward can take multiple forms -- in traditional RL problems it was attempting to approximate the exact environment reward for the problem, but we will see in RLHF that reward models actually output a probability of a certain input being "of high quality" (i.e. the chosen answer among a pairwise preference relation).
The practice of reward modeling for RLHF is closely related to inverse reinforcement learning, where the problem is to approximate an agent's reward function given trajectories of behavior [@ng2000algorithms], and other areas of deep reinforcement learning. 
The high-level problem statement is the same, but the implementation and focus areas are entirely different, so they're often considered as totally separate areas of study.

The most common reward model, often called a Bradley-Terry reward model and the primary focus of this chapter, predicts the probability that a piece of text was close to a "preferred" piece of text from the training comparisons.
Later in this section we also compare these to Outcome Reward Models (ORMs), Process Reward Models (PRMs), and other types of reward models.

*Throughout this chapter, we use $x$ to denote prompts and $y$ to denote completions. This notation is common in the language model literature, where methods operate on full prompt-completion pairs rather than individual tokens.*

![The reward model in RLHF plays the role of the environment component that returns rewards in standard RL. The key difference is that in RLHF, we get to control and learn this reward function from human preferences, rather than having it fixed by the environment.](images/rlhf-overview.png){#fig:rm-role-in-rlhf}

## Training a Bradley-Terry Reward Model

The canonical implementation of a reward model is derived from the Bradley-Terry model of preference [@BradleyTerry].
There are two popular expressions for how to train a standard reward model for RLHF -- they are mathematically equivalent.
To start, a Bradley-Terry model of preferences defines the probability that, in a pairwise comparison between two items $i$ and $j$, a judge prefers $i$ over $j$:

$$P(i > j) = \frac{p_i}{p_i + p_j}.$$ {#eq:bradterry}

The Bradley-Terry model assumes that each item has a latent strength $p_i > 0$, and that observed preferences are a noisy reflection of these underlying strengths.
It is common to reparametrize the Bradley-Terry model with unbounded scores, where $p_i = e^{r_i}$, which results in the following form:

$$P(i > j) = \frac{e^{r_i}}{e^{r_i} + e^{r_j}} = \sigma(r_i-r_j).$$ {#eq:bradterry_unbounded}

Here $\sigma(z) = \frac{1}{1 + e^{-z}}$ is the logistic (si

## Source: `raw-material/extracted/rlhfbook/06-policy-gradients.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "Reward Modeling"
prev-url: "05-reward-models"
page-title: Reinforcement Learning
search-title: "Chapter 6: Reinforcement Learning"
meta-description: "Policy gradient methods for RLHF and LLM post-training, including PPO, REINFORCE, RLOO, GRPO, and implementation details."
next-chapter: "Reasoning and Inference-Time Scaling"
next-url: "07-reasoning"
lectures:
  - video: "https://www.youtube.com/watch?v=K_Sj_-1BUMM&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=4"
    label: "Lecture 3: Understanding Policy Gradient Algorithms for RL on LLMs"
  - video: "https://www.youtube.com/watch?v=i-AIMpZHgeg&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=5"
    label: "Lecture 4: Implementing RL Algorithms for LLMs"
---

# Reinforcement Learning

In the RLHF process, the reinforcement learning algorithm slowly updates the model's weights with respect to feedback from a reward model.
The policy -- the model being trained -- generates completions to prompts in the training set, then the reward model scores them, and the reinforcement learning optimizer takes gradient steps based on this information (see @fig:rlhf-overview for an overview).
This chapter explains the mathematics and trade-offs across various algorithms used to learn from the signal the reward model gives to on-policy data.
These algorithms are run for a period of many epochs, often thousands or millions of batches across a larger set of prompts, with gradient updates in between each of them.

## The Role of Reinforcement Learning in RLHF

The algorithms that popularized RLHF for language models were policy-gradient reinforcement learning algorithms. 
These algorithms, such as Proximal Policy Optimization (PPO), Group Relative Policy Optimization (GRPO), and REINFORCE, use recently generated samples to update their model (rather than storing scores in a replay buffer like algorithms, e.g. Deep Q-Networks, DQN, used in popular projects such as AlphaGo).
In this section we will cover the fundamentals of the policy gradient algorithms and how they are used in the modern RLHF framework.

At a machine learning level, this section is the subject with the highest complexity in the RLHF process.
However, as with most modern AI models, the largest determining factor in its success is the data provided as inputs to the process.

![Overview of the RLHF training loop. A prompt from the dataset is passed to the tuned policy, which generates a completion. The reward model scores this completion, while the frozen initial model (typically the instruction-tuned model before RL) computes log probabilities on the same text to calculate a KL penalty that prevents excessive drift. The combined reward signal then drives a reinforcement learning update to the policy parameters.](images/rlhf-overview.png){#fig:rlhf-overview}

When RLHF came onto the scene with ChatGPT, it was largely known that they used a variant of PPO, and many initial efforts were built upon that.
Over time, multiple research projects showed the promise of REINFORCE-style algorithms [@ahmadian2024back] [@wang2024helpsteer2p], touted for their simplicity over PPO without a separate value model (saves memory and therefore the number of GPUs required) and with simpler advantage estimation (no Generalized Advantage Estimation, GAE, which is a method to compute advantages used for variance reduction in policy gradient algorithms).
More algorithms have emerged, including Group Relative Policy Optimization, which is particularly popular with reasoning tasks, but in general many of these algorithms can be tuned to fit a specific task.
In this chapter, we cover the core policy gradient setup and the three algorithms mentioned above due to their central role in the establishment of a canonical RLHF literature.

At its simplest, the RL stage of RLHF requires two models: a policy (the model being trained) and a reward model that scores its outputs (as covered in the previous chapter).
A copy of the policy before RL serves as the reference model for computing a KL penalty (this model is frozen, i.e. it is not updated with gradients from the automatic differentiation engine).
The most complex algorithm covered here, PPO, adds a fourth model -- a learned value function used to estimate how good each t

## Source: `raw-material/extracted/rlhfbook/07-reasoning.md`

<!--
  Copyright (c) 2025-2026 Nathan Lambert.
  Licensed under CC BY-NC-SA 4.0:
  https://creativecommons.org/licenses/by-nc-sa/4.0/
  Full license: https://github.com/natolambert/rlhf-book/blob/main/LICENSE-CHAPTERS
-->
---
prev-chapter: "Reinforcement Learning"
prev-url: "06-policy-gradients"
page-title: Reasoning and Inference-Time Scaling
search-title: "Chapter 7: Reasoning and Inference-Time Scaling"
meta-description: "Reasoning training and inference-time scaling in post-training, including RLVR and thinking models."
next-chapter: "Direct-Alignment Algorithms"
next-url: "08-direct-alignment"
lectures:
  - video: "https://www.youtube.com/watch?v=o4AB5xHIDdM&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=7"
    label: "Lecture 5: The Rise of Reasoning Models"
---

# Reasoning and Inference-Time Scaling

Reasoning models and inference-time scaling enabled a massive step in language model performance at the end of 2024, through 2025, and into the future.
Inference-time scaling is the ability to improve model performance by using more computation during generation, such as producing longer reasoning chains or sampling multiple responses.
Language models trained to think extensively before answering exploit this property remarkably well.
These models, trained with a large amount of reinforcement learning with verifiable rewards (RLVR) [@lambert2024t], still utilize large amounts of RLHF.
In this chapter we review the path that led the AI community to a transformed appreciation for RL's potential in language models, review the fundamentals of RLVR, highlight key works, and point to the future debates that will define the area in the next few years.

## The Role of RLVR

To start, at the 2016 edition of the Neural Information Processing Systems (NeurIPS) conference, Yann LeCun first introduced his now-famous cake metaphor for where learning happens in modern machine learning systems:

> If intelligence is a cake, the bulk of the cake is unsupervised learning, the icing on the cake is supervised learning, and the cherry on the cake is reinforcement learning (RL).

This analogy is now largely complete with modern language models and recent changes to the post-training stack.
RLHF was the precursor to this, and RL for reasoning models, primarily on math, code, and science topics, was its confirmation.
In this analogy: 

- Self-supervised learning on vast swaths of internet data makes up the majority of the cake (especially when viewed in compute spent in FLOPs), 
- The beginning of post-training in supervised fine-tuning (SFT) for instructions tunes the model to a narrower distribution, and 
- Finally "pure" reinforcement learning (RL) is the cherry on top. The scaled up reinforcement learning used to create the new "reasoning" or "thinking" models is this finishing piece (along with the help of RLHF, which isn't considered classical RL, as we'll explain).

This little bit of reasoning training emerged with **thinking models** that use a combination of the post-training techniques discussed in this book to align preferences along with RL training on verifiable domains to dramatically increase capabilities such as reasoning, coding, and mathematics problem solving.

The training method for these models, Reinforcement Learning with Verifiable Rewards (RLVR) [@lambert2024t], proceeds very similarly to RLHF, but it makes the reward model optional in lieu of a scoring function that returns a positive reward when the answer is correct and 0 otherwise.

For example, consider how different it is to score responses for RLHF versus RLVR.
In RLHF, a reward model must evaluate subjective qualities:

> **Prompt**: Explain the concept of opportunity cost in economics.
>
> **Response**: Opportunity cost is the value of the next best alternative you give up when making a decision. For example, if you spend an hour studying instead of working, the opportunity cost is the wages you could have earned...

Scoring this response requires judging clarity, accuracy, completeness, and helpfulness -- all qualities that require learned preferences and lack a definitive correct answer.

In contrast, RLVR uses verification functions that return definitive scores.
For mathematics:

> **Prompt**: What is the sum of all prime numbers less than 20?
>
> **Response**: The prime numbers less than 20 are 2, 3, 5, 7, 11, 13, 17, and 19.
> Adding them: 2 + 3 = 5, then 5 + 5 = 10, then 10 + 7 = 17, then 17 + 11 = 28, then 28 + 13 = 41, then 41 + 17 = 58, and fi
