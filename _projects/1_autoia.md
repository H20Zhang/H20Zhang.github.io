---
layout: page
title: AutoIA @ ByteDance
description: A Platform for Autonomous Research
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

I founded and lead **AutoIA** (Automated Intelligence Architecture Platform) at ByteDance. Our current focus is enabling AI agents to evolve their own harnesses through autonomous experimentation.

## Semantic data infrastructure

AutoIA’s **extensible semantic data infrastructure** lets research agents change how a harness manages context, uses tools, and applies reusable skills. They can compare alternative designs on the same tasks and inspect where each one succeeds or fails.

## Profiling and verification

Consider an agent that reports the wrong monthly expense total. Did it miss a receipt or add the amounts incorrectly? The answer determines whether to improve retrieval or calculation. AutoIA helps research agents diagnose the failure and verify whether a proposed change fixes it.

## Autonomous experimentation

Research agents run controlled experiments to compare each candidate with a baseline. For example, a new retrieval strategy might find more receipts but slow down every request. Agents can weigh accuracy against latency and cost, then use the results to plan the next experiment.

## Deployment and early results

AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on more than ten benchmarks in agent memory, RAG, and data agents.

## Roadmap

The next question is whether experience improves the research process itself. On an unseen workload, can an agent with access to earlier experiments find a better design than the same agent starting fresh, given the same experimental budget?

A related goal is to use these environments for reinforcement learning, training agents to choose tools and manage both their immediate context and long-term memory.
