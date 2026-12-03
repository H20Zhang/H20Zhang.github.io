---
layout: single
title: "Making Intelligence Cumulative: An AI System as an Evolving Codec"
seo_title: "Making Intelligence Cumulative: An Evolving Codec | Hao Zhang"
date: 2026-12-03 17:00:00 +0800
permalink: /blog/2026/cumulative-intelligence-codec/
categories:
  - Agent
  - AI
  - Data Systems
lang: en
translation_url: /blog/2026/cumulative-intelligence-codec-zh/
translation_lang: zh
translation_label: 中文
description: "A compression-inspired view of how models, skills, tools, and context turn past experience into cheaper and more reliable future intelligence."
tags:
  - AI Agents
  - Context Infrastructure
  - Agent Learning
  - Memory
  - Information Theory
key_points:
  - A short instruction is useful because much of its meaning is already shared between the human and the system.
  - Models, skills, and tools are different representations of reusable experience; external state plays a different role.
  - Intelligence compounds when verified experience reduces the cost of solving future tasks, not merely when more experience is stored.
  - Where experience should live is a workload-dependent optimization problem.
---

In my first essay, [The Next Generation of Context Management](/blog/2026/next-gen-agent-en/), I argued that we should maintain the world a model can perceive, rather than merely fill its context window. In the [second essay](/blog/2026/shared-information-world-ai-agents/), I asked how humans and many agents could share and maintain that world.

There is a third question: **once intelligence has done something useful in that world, how much of that work should the next agent have to do again?**

Imagine asking an agent to implement a new database operator. The first time, it reads the codebase, discovers conventions, experiments with implementations, fixes corner cases, and validates the result. Next month, a different agent receives a similar request. Ideally, it should not have to rediscover the same knowledge.

This is what I mean by making intelligence cumulative. A useful way to think about it is through compression.

## 1. A prompt is a short description, not a complete specification

Consider the instruction "add a join operator." A few words can lead to thousands of lines of code. The missing information has not appeared out of nowhere. Much of it is already available in the model, the codebase, the system's tools, and the conventions shared with the human.

Let $Z$ be the instruction, $S_t$ the external state at time $t$, and $M$ the reusable capabilities of the system. A context construction mechanism $Q$ selects information from the state:

$$
c = Q(Z,S_t,M), \qquad \hat X = D_M(Z,c).
$$

Here $D_M$ denotes the entire execution process, including reasoning and tool use, rather than just the next-token predictor. For an interactive task, context is updated throughout the execution. $X$ denotes a desired outcome, and $\hat X$ the actual one.

The analogy is conditional decoding: a short description can specify a complex artifact when the decoder already has the relevant knowledge. In information theory, [source coding with side information](https://doi.org/10.1109/TIT.1976.1055508) formalizes a related communication problem. But ordinary prompts are not entropy codes, and human intentions are often incomplete or formed during interaction. There may be many acceptable outcomes rather than a single original message to reconstruct.

The practical goal is therefore not lossless reconstruction of some hidden string. It is to produce an acceptable outcome with as little additional human specification and computation as possible.

## 2. The anatomy of an evolving codec

| Component | Role in this view | What it contributes |
|---|---|---|
| Prompt | Task description $Z$ | New intent and constraints |
| External world / database | State $S_t$ | Current facts, private data, authoritative records |
| Context / memory retrieval | Side-information acquisition $Q$ | Selects task-relevant evidence under a budget |
| Model weights | Parametric decoder | Generalization, implicit patterns and judgment |
| Skills | Interpreted decoder extensions | Explicit procedures, conventions and reusable heuristics |
| Harness / tools | Executable decoder extensions | Orchestration, algorithms, execution and checks |
| Reasoning / exploration | Decoding work | Planning, computation, experimentation |
| Verifier / human feedback | Outcome evaluation | Evidence about errors and successful behavior |

The same component can play several roles. A harness may also implement $Q$ or a verifier; a tool can observe or change external state. Memory may contain factual records, successful trajectories or procedural knowledge. The distinction is semantic, not a taxonomy of software packages.

The important separation is between **knowing how to do something and knowing what is true right now.** A model may know how to calculate a balance, but it cannot infer an arbitrary current account balance from general knowledge alone. Such facts must remain grounded in authoritative state. They may be losslessly compressed, or represented approximately when the task permits, but should not be replaced with a plausible guess.

## 3. Model, Skill, Tool: three ways to retain experience

Suppose an agent discovers how to implement a new operator correctly.

It could record a skill describing the relevant interfaces and common mistakes. That is fast to update, inspect and roll back. It could implement a scaffolding tool or a compiler pass, making a stable transformation executable instead of repeatedly interpreting instructions. Or it could use a collection of verified tasks to train a model that generalizes the underlying design pattern to unfamiliar operators.

These are different representations of experience, each with a different cost structure.

| Representation | Particularly suitable for | Main trade-off |
|---|---|---|
| Model | Broadly reusable, implicit patterns and adaptive judgment | Training cost, interference, limited inspectability |
| Skill | Explicit, changing, locally applicable procedures | Runtime interpretation and selection |
| Tool / harness | Stable, formalizable operations and enforceable constraints | Engineering, maintenance and interface rigidity |

Code is not just a way to execute knowledge. **Code is a way to preserve the result of previous reasoning.** A SQL engine embodies decades of work on relational execution. An agent using SQL does not need to reconstruct join algorithms, null semantics and transaction machinery every time. It can operate at the level of intent while delegating implementation to an executable abstraction.

That is also why a more powerful model does not automatically make every tool obsolete. A known algorithm may remain cheaper, faster, more auditable and easier to verify than repeatedly generating it. Conversely, when a tool's scope is too narrow, a learned policy may generalize better.

The interesting question is not whether intelligence belongs inside or outside the model. It is where a piece of experience should live, and when it should move.

## 4. Two loops: execution and learning

The system has two complementary paths.

<div role="img" aria-label="Execution: prompt and external state feed a decoder consisting of model, skills and tools; its outcome is evaluated. Learning: evidence and traces update the model, skills, tools and context infrastructure." style="border:1px solid var(--global-divider-color, #888);border-radius:8px;padding:1rem;margin:1.5rem 0;text-align:center;">
  <div style="font-size:.8em;letter-spacing:.06em;font-weight:bold;">ONLINE · EXECUTION</div>
  <div style="margin:.7rem 0;"><strong>Prompt Z</strong> &nbsp; + &nbsp; <strong>State Sₜ → Context c</strong></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:6px;padding:.7rem;margin:.4rem 0;"><strong>Reusable decoder M</strong><br>Model · Skill · Tool / Harness<br><small>Reasoning, search and execution</small></div>
  <div>↓</div>
  <div><strong>Outcome X̂</strong> → <strong>Verifier / human feedback</strong></div>
  <div>↓</div>
  <div style="border-top:1px solid var(--global-divider-color, #888);margin:.8rem 0;padding-top:.7rem;font-size:.8em;letter-spacing:.06em;font-weight:bold;">OFFLINE / CONTINUAL · LEARNING</div>
  <div>Traces · failures · verified successes · new observations</div>
  <div>↓</div>
  <div><strong>Attribute → abstract → validate → place</strong></div>
  <div>↺ Model · Skill · Tool · Context / State</div>
</div>

Execution uses what the system already knows to solve the current task. Learning turns what happened into a better system for future tasks.

The difference between a desired outcome and the actual outcome is a residual in a broad sense. For code, it may be a failing test; for retrieval, missing evidence; for an interaction, a human correction. More generally, we can define a task-dependent loss $d(X,\hat X)$, or evaluate an outcome against a set of acceptable results. There is no natural subtraction operation over arbitrary artifacts, and a verifier is only a partial observation of quality.

Failures tell us what is missing. Successful trajectories tell us what can be reused. Exploration can reveal a better method even when the original result was already correct. The feedback loop should use all three.

A wrong date might require repairing state or provenance. A repeated procedural mistake might justify updating a skill. A stable invariant might deserve an executable check. A systematic weakness across many domains might be a candidate for model training. Updating the wrong layer is expensive and can make the system worse.

## 5. An MDL-inspired objective for cumulative intelligence

The [Minimum Description Length principle](https://arxiv.org/abs/math/0406077) provides a useful starting point. In its two-part form, one balances the length of a model against the length of the data encoded with its help:

$$
L(M) + L(\mathcal E\mid M).
$$

A system that stores every experience independently has little reusable structure. A system that extracts useful regularities may describe future experience more economically.

For an agent system, however, bits alone are not the right objective. Human attention, execution time, training, verification, and maintenance have different costs. One possible systems formulation is:

$$
\begin{aligned}
\min_{M,Q}\quad & C_{\mathrm{build}}(M,Q)
+ C_{\mathrm{maint}}(M,Q)\\
&+ \mathbb E_{\tau\sim P}\sum_{i=1}^{N}
\big[C_{\mathrm{human},i}+C_{\mathrm{context},i}\\
&\qquad+C_{\mathrm{exec},i}+C_{\mathrm{verify},i}
+C_{\mathrm{repair},i}\big]\\
\text{s.t.}\quad & \mathbb E[d(X,\hat X)]\le \epsilon.
\end{aligned}
$$

Here $P$ is a future workload distribution (the expectation is over a workload of $N$ tasks); costs are measured in a common utility or monetary unit over that horizon. State acquisition and maintenance must also be accounted for. Critical safety and correctness constraints may need separate hard guarantees. This is an MDL-inspired engineering objective, not a coding theorem.

The placement decision is an amortization problem. A tool costing 20 hours to build but saving five minutes per task breaks even after 240 uses, before maintenance and quality differences. A rare or rapidly changing procedure may remain a skill. Training may make sense when the pattern transfers across a sufficiently broad distribution of tasks.

Short descriptions and short computations are not the same thing. A compact program may take a very long time to run; tokens are only one observable proxy for computation. The objective is to reduce the total cost of reliably realizing intent, not to minimize prompt length or reasoning tokens in isolation.

## 6. What would it mean to measure progress?

A system is not self-improving merely because its memory grows or its agents rewrite their own instructions.

I would evaluate cumulative intelligence on a sequence of tasks, separating experience collection from held-out future tasks. Compare a fixed model and harness, retrieval of raw histories, skill induction, tool synthesis, model learning, and combinations of these, with comparable experience and budgets.

Measure task quality alongside human clarification and correction, retrieval and execution cost, latency, and the cost of building and maintaining the learned artifacts. Test transfer to unfamiliar tasks, resistance to stale information, and regression on previously solved cases. Hold the underlying model fixed when isolating environment-side learning, and account for training compute when comparing model updates.

The resulting question is simple: **at the same quality level, does the next task cost less because the previous tasks were performed?** Repeated exact tasks are only the beginning. The more interesting test is whether the system saves work on tasks it has never seen before.

This connects back to the information infrastructure of the previous essays. Experiences have to be recorded with provenance, accessible to different agents, validated before promotion, and invalidated when their assumptions change. Learning also needs environments that supply tasks, interventions and credible feedback. Otherwise the system may compound mistakes rather than intelligence.

## 7. Making intelligence cumulative

The three essays are three views of the same problem: perception, coordination, and accumulation.

Context infrastructure makes knowledge available to intelligence. Shared information state makes that knowledge available across agents. Learning across models, skills, tools and environments turns the work of today's intelligence into the capabilities of tomorrow's.

I do not think the final form is a single model with an infinitely long memory, nor a fixed collection of increasingly elaborate agent harnesses. I think it is a system that can discover regularities through work, choose how to represent them, and make them usable by future intelligence.

**The goal is not merely to make intelligence abundant. It is to make the work of intelligence cumulative.**

