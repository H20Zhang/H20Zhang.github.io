---
layout: single
title: "Context as a Rate-Distortion Problem: Engineering the Side Information of Intelligence"
seo_title: "Context as a Rate-Distortion Problem | Hao Zhang"
date: 2026-12-03 17:01:00 +0800
permalink: /blog/2026/context-rate-distortion/
categories:
  - Agent
  - AI
  - Data Systems
lang: en
translation_url: /blog/2026/context-rate-distortion-zh/
translation_lang: zh
translation_label: 中文
description: "A rate-distortion-inspired systems view of indexing, retrieval, compression, and isolation for agents with bounded attention and computation."
tags:
  - Context Infrastructure
  - Information Theory
  - Agent Memory
  - Retrieval
  - Data Systems
key_points:
  - Context is a task-conditioned representation of external state, not a smaller copy of the world.
  - Indexing, selection, compression, and isolation address different costs in the side-information path.
  - The value of evidence depends on the decoder, the task, and the cost of acquiring and using it.
  - The system should learn how to construct context while preserving reliable physical mechanisms and authoritative state.
---

In [the previous essay](/blog/2026/cumulative-intelligence-codec/), I described an AI system as an evolving codec: a human provides a short description of a task, and a combination of model, skills, tools, and external information turns that description into an outcome.

Here I want to zoom in on one part of that system: the boundary between the external world and the model.

The external world may be arbitrarily large. The model has a finite context window, limited computation, and imperfect ability to use what it sees. What should pass through this boundary?

I think this question is better framed as a **task-conditioned rate-distortion problem** than as a retrieval problem alone.

## 1. Context is a representation of the world for a task

Let $S_t$ be the accessible external state, $Z$ the task description, $M$ the available decoder (model, skills and tools), and $X$ the task's desired outcome. A context system constructs a representation $c$:

$$
c=Q(Z,S_t,M),\qquad \hat X=D_M(Z,c).
$$

The context system does not need to reproduce the whole state. It needs to preserve whatever the decoder requires to produce an acceptable outcome. A representation that is excellent for debugging a query optimizer may be useless for reconciling a financial report, even when both tasks access the same database.

This is related to the [Information Bottleneck method](https://arxiv.org/abs/physics/0004057), which trades off representation size against information retained about a target variable. In an idealized setting with a fixed decoder identity $M$, a conditional variant of that trade-off is:

$$
\min_Q\ I(S_t;c\mid Z,M)-\beta I(X;c\mid Z,M).
$$

Here the first term measures information retained from the state, while the second measures information retained about the target. This requires a specified joint distribution over tasks, states and outcomes. The representation must be generated from accessible observations, not from the unknown answer.

The relation to [rate-distortion theory](https://doi.org/10.1109/TIT.1976.1055508) is useful, but a real context pipeline is not literally a Wyner–Ziv codec. Tokens are not Shannon bits, models are not optimal decoders, and task losses need not be reconstruction losses.

For a real agent, I would instead optimize something like:

$$
\begin{aligned}
\min_{Q,D_M}\quad &\mathbb E[d(X,\hat X)]\\
&+\lambda\mathbb E[\ell(c)]\\
&+\mu\mathbb E[C_{\mathrm{access}}+C_{\mathrm{compute}}]\\
\text{s.t.}\quad &\ell(c)\le B.
\end{aligned}
$$

Here $\ell(c)$ is the representation length in tokens, $B$ the context budget after reserving room for other inputs and output, and $d$ a task-level loss. Acquisition and computation include tool calls, subagents, and downstream reasoning. Index construction and maintenance must additionally be amortized across the workload. In a multi-step agent, the budget applies to each active context, while the costs accumulate across the trajectory.

Some constraints, such as permission checks or an exact financial invariant, should not be traded away for token savings.

## 2. Four operations on the side-information path

<div role="img" aria-label="External state feeds physical access structures, then retrieval and representation construction, then bounded model context. Isolated subagents may perform additional exploration, returning compact evidence with provenance. Feedback updates the structures and policies." style="border:1px solid var(--global-divider-color, #888);border-radius:8px;padding:1rem;margin:1.5rem 0;text-align:center;">
  <div><strong>External state Sₜ</strong><br><small>Documents · Databases · Code · Memory</small></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>1 · Index and organize</strong><br><small>Physical access paths and derived structures</small></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>2 · Retrieve and select</strong><br><small>Task-conditioned evidence acquisition</small></div>
  <div>↓</div>
  <div style="border:1px solid var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>3 · Compress and reconcile</strong><br><small>Preserve evidence, constraints and uncertainty</small></div>
  <div>↓</div>
  <div style="border:1px dashed var(--global-divider-color, #888);border-radius:5px;padding:.55rem;margin:.4rem 0;"><strong>4 · Isolate and delegate</strong><br><small>Separate working contexts; return results and evidence</small></div>
  <div>↓</div>
  <div><strong>Bounded context c → Decoder M → Outcome X̂</strong></div>
  <div style="border-top:1px solid var(--global-divider-color, #888);margin-top:.8rem;padding-top:.7rem;"><small>Task Z conditions every operation · verification and traces feed future maintenance</small></div>
</div>

These operations may be interleaved, repeated or bypassed. Isolation is a cross-cutting mechanism, not necessarily the final pipeline stage.

| Operation | Systems role | Primary benefit |
|---|---|---|
| Indexing / organization | Precomputed access paths and representations | Reduce the cost of finding evidence |
| Retrieval / reranking | Task-conditioned selection | Acquire useful evidence under a budget |
| Compression / reconciliation | Task-dependent representation construction | Preserve relevant meaning and state semantics |
| Isolation / delegation | Partitioned computation and communication | Bound interference and working-set size |

### Indexing: precompute what future tasks should not rediscover

An inverted index, vector index, schema graph, or temporal entity graph changes how information can be accessed. An index may resemble a codebook when it quantizes or encodes data, but an ordinary index is primarily an access structure, not a compression code. It can even increase total storage.

A B-tree can support logarithmic lookup under appropriate assumptions; inverted-index cost depends on postings and query structure; ANN indexes have workload-dependent recall and cost. There is no universal transformation from linear to logarithmic search.

What matters is amortization: pay some organization cost once so future agents do not have to repeatedly scan, infer schema relationships, or rediscover aliases. This is where database systems contribute directly to cumulative intelligence.

### Retrieval: select evidence that changes the outcome

The ideal information-theoretic quantity $I(X;c\mid Z,M)$ measures how much uncertainty about the target the representation resolves. But maximizing it is not generally equivalent to maximizing task utility for a bounded, imperfect model.

Evidence matters because it changes a decision, supports verification, or enables an action. A single failing test can be worth more than a hundred semantically similar documents. Two pieces of evidence may be useless individually but decisive together. Retrieval should therefore consider marginal value given evidence already acquired, not only independent relevance scores.

### Compression: remove redundancy without destroying future options

Compaction, summarization and truncation can reduce the working context. But they must preserve task-specific constraints, exceptions, provenance, and unresolved conflicts.

A preference for spicy food last week and a dietary restriction yesterday may both be valid under different scopes. A system should distinguish superseded claims from temporary exceptions, not simply overwrite older information with newer text.

The safer architecture is to preserve authoritative records and construct a compact, task-specific view that can be reconstructed or expanded. A summary should not silently become the new source of truth. This is precisely the shared-state problem discussed in [the second essay](/blog/2026/shared-information-world-ai-agents/).

### Isolation: spend computation without polluting the parent context

A subagent may inspect fifty files and return a short diagnosis. The parent does not need every failed search query or intermediate hypothesis. It needs the conclusion, evidence locations, uncertainty, and any decision-relevant exceptions.

This is closer to partitioning working sets and designing a communication interface between computations than to filtering noise in a physical channel. Isolation can lower parent-context cost while increasing total compute and introducing information loss at the boundary. The system should retain access to the underlying trace when needed.

## 3. The value of information is a property of the task and the decoder

Suppose an agent is modifying a database join operator. An ANN retriever returns descriptions of similar operators, while a schema or dependency graph identifies the exact call sites. The most useful next observation may instead be a test revealing the semantics of NULL keys.

A relevance metric cannot fully capture this choice. Let $L_M(c)$ be the expected task loss of the bounded decoder given context $c$. A simple decision rule for an additional observation $e$ is:

$$
V(e\mid c,Z,M)
=L_M(c)-\mathbb E_e[L_M(c\oplus e)].
$$

The expectation is over possible observations from a candidate acquisition action, with the task and current evidence fixed; the notation suppresses that action and its cost. The agent should acquire it when expected benefit outweighs acquisition, context and downstream computation costs, subject to mandatory verification requirements. For complementary evidence, the same reasoning must be applied to sets or sequences of observations.

There is an important distinction here. Under ideal Bayesian decision-making, free information cannot hurt because the decision-maker can ignore it. A real model cannot necessarily ignore it. Extra documents can introduce distraction, contradictory claims or misleading shortcuts. So additional context can raise actual loss even when it increases available information.

The context system should optimize the **value of information that the actual decoder can use**, not a signal-to-noise ratio defined independently of the decoder.

## 4. Learn the policy; retain reliable mechanisms

This gives another way to draw the boundary between models and tools.

The physical mechanisms for state access, indexing, versioning, permission enforcement, context isolation, budget accounting and deterministic verification should be reliable and independently testable. They embody knowledge that does not need to be rediscovered for every task.

But which index to use, which query to run, how to combine sources, when to compact, when to delegate, and when to stop are context-construction policies. They can be explored by agents, captured as skills, compiled into stable workflows, or learned into model weights. Some policies also have deterministic components, and some physical mechanisms can themselves be learned. The boundary is an engineering choice, not a permanent separation.

This is familiar from database systems: a physical operator implements a mechanism; the optimizer chooses a plan. An agent context system faces a broader optimization problem because both the information needed and the downstream computation may be unknown before execution.

I think the highest-leverage research direction is to close this loop: **let task feedback improve both the access structures and the policy that uses them.** A repeated retrieval failure may indicate a missing index or schema relation rather than a bad planner. A repeated success may reveal an evidence pattern worth materializing. A model trained on validated context-construction trajectories may learn to select these structures without expensive exploration.

## 5. How to evaluate a context system

The natural experiment is to measure the quality-cost frontier for a fixed workload and decoder, then repeat with different decoder capabilities.

Compare full-context or scan-based approaches, conventional top-k retrieval, agentic search, task-conditioned compression, and isolation. Include the proposed adaptive combinations, and measure both cold-start cost and amortized cost as the system accumulates experience.

The primary metric should be end-to-end task success at a fixed total budget, or total cost at a fixed quality target. Supporting measurements include evidence sufficiency, context length, search and reasoning tokens, tool calls, latency, index build and update cost, and human correction. Test on held-out tasks and changing state, especially when critical evidence is rare, distributed across sources, or contradictory.

A better retrieval score is useful only to the extent that it translates into better task outcomes or lower costs. More context is useful only when the decoder can make productive use of it.

This connects the first essay's perceivable world to the third essay's evolving codec. A context system is not simply a channel that carries knowledge to intelligence. It is an active system that decides which knowledge becomes available, in which representation, at which cost, to which decoder.

**The goal is not to fit more of the world into the model. It is to make the relevant world cheaper to perceive, and therefore cheaper to reason about.**
