---
layout: page
title: AutoIA @ ByteDance
description: Autonomous Research on Agent Harnesses
importance: 1
category: systems
project_group: bytedance
external_url: https://www.volcengine.com/product/context-search
external_label: Volcano Engine ContextSearch
related_publications: false
highlights:
  - label: Role
    value: Project founder & lead
  - label: Early Internal Evaluations
    value: Matched or exceeded the best published results on more than ten benchmarks
  - label: Workloads
    value: Agent memory · RAG · Data agents
research_support:
  - area: Agent memory
    papers:
      - name: AdaMM
        venue: arXiv 2026
        url: /publications/#Arxiv-26-3
        summary: Adds queryable analytic memory alongside retrieval memory to support filtering, aggregation, ranking, and temporal comparison over multimodal histories.
        role: Memory modeled as queryable derived views over multimodal histories.
      - name: IGMem
        venue: ICLR 2027
        url: /publications/#Submitted-26-IGMem
        summary: Interaction-grounded memory for multimodal, multi-party conversations.
        role: Memory organized around the interactions it comes from.
  - area: Retrieval
    papers:
      - name: GATOR
        venue: ICLR 2027
        url: /publications/#Submitted-26-GATOR
        summary: Granularity-aware, token-optimized routing for efficient multimodal retrieval.
        role: Retrieving context at the right granularity for its token cost.
---

**How can AI agents improve their own harnesses through experimentation?**

I founded and lead **AutoIA** (Automated Intelligence Architecture Platform) at ByteDance to investigate this question. Research agents use AutoIA to improve how they acquire and manage context, use and build tools, and develop reusable skills.

Consider an agent asked to compare expenses across months. It might retrieve several relevant receipts and still miss one. Would a different retrieval strategy help, or should the system extract dates and amounts into a table and compute the totals directly? An agent could also develop a reusable skill for checking that every receipt is accounted for. AutoIA lets research agents compare these approaches on the same tasks.

## A programmable design space

AutoIA’s **programmable data engine** lets agents redesign how information is represented, processed, and accessed. Its **Context IR** combines relational operations such as joins and aggregation with retrieval, fusion, and reranking. Builder agents can change how a system represents data, which indexes it builds, and which tools it exposes. Each version of the context layer can be evaluated against a fixed data snapshot.

## Profiling and verification

An aggregate score tells us how often an agent succeeds. To understand why it failed, researchers can trace a benchmark result down to a single attempt, inspect the tool calls, and see which records came back. In the receipt example, that evidence helps distinguish a missing record from an arithmetic error.

AutoIA’s **profiler and verifier** run deterministic checks on execution traces without calling a language model. Agents can also replay workloads to measure latency and throughput, so they can compare a candidate with the baseline on both task quality and serving cost.

## Autonomous experimentation

Research agents use the evidence to propose changes and run controlled experiments in parallel. AutoIA records the hypotheses, designs, and outcomes in a **research ledger**. It tracks the Pareto frontier so that agents can retain alternatives with different quality and performance tradeoffs. Later experiments can draw on failed attempts as well as successful ones.

## Deployment and early results

AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on more than ten benchmarks in agent memory, RAG, and data agents.

## Roadmap

The next question is whether experience improves the research process itself. On an unseen workload, can an agent with access to earlier experiments find a better design than the same agent starting fresh, given the same experimental budget?

A related goal is to use these environments for reinforcement learning, training agents to choose tools and manage both their immediate context and long-term memory.
