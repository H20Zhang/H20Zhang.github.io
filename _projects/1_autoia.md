---
layout: page
title: AutoIA @ ByteDance
description: A context engine for long-horizon agents that organizes data, documents, and memory into a queryable Context IR, and improves both that context and agent harnesses from experience.
importance: 1
category: systems
project_group: bytedance
external_url: https://www.volcengine.com/product/context-search
external_label: Volcano Engine ContextSearch
related_publications: false
highlights:
  - label: My Role
    value: Started the project · lead research & architecture
  - label: Core Abstraction
    value: Composable Context IR over files, databases & apps
  - label: Early Results
    value: At or above best published results on 10+ benchmarks
research_support:
  - area: Agent memory
    papers:
      - name: AdaMM
        venue: arXiv 2026
        url: /publications/#Arxiv-26-3
        summary: Adds queryable analytic memory alongside retrieval memory to support filtering, aggregation, ranking, and temporal comparison over multimodal histories.
        role: Memory modeled as queryable derived views over multimodal histories.
      - name: IGMem
        venue: Submitted 2026
        url: /publications/#Submitted-26-IGMem
        summary: Interaction-grounded memory for multimodal, multi-party conversations.
        role: Memory organized around who said and did what across multi-party, multimodal interactions.
  - area: Context retrieval
    papers:
      - name: GATOR
        venue: Submitted 2026
        url: /publications/#Submitted-26-GATOR
        summary: Granularity-aware, token-optimized routing for efficient multimodal retrieval.
        role: Retrieving context at the right granularity under a token budget.
---

AutoIA is a context engine for long-horizon agents that I started and lead at ByteDance. It organizes the knowledge agents work with—structured data, documents, and memory—into a queryable **Context IR**, and improves both that context and the agents' harnesses from task experience. AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on **more than ten benchmarks** spanning data agents, agent memory, and RAG.

## Problem

Over long horizons, agents fail less often for lack of reasoning than for lack of context. Knowledge is scattered across files, databases, and apps; useful tools are missing; and each task repeats setup work that earlier tasks already did. What one agent learns rarely carries over to the next task, or to other agents.

## Approach: IR-first

Database systems taught a durable lesson: **explicit intermediate representations make complex systems easier to reason about, optimize, and control.** AutoIA applies this lesson to agent context. Instead of evolving arbitrary generated code, it represents source data and derived context—summaries, entities, views, memory—in a composable Context IR. LLM agents explore unfamiliar workloads and propose changes; the IR gives those changes a common foundation for validation, reuse, and optimization.

## How it works

| Mechanism | What it does |
| --- | --- |
| **Context IR** | One queryable representation for source data (documents, tables, app records) and derived context (summaries, entities, views). Schemas and ontologies evolve; memory is modeled as derived relations; indexes and caches serve as access paths. |
| **Agent-team construction** | Builder agents discover unfamiliar sources and construct context views, ingestion workflows, memory, tools, and skills, reusing prior solutions. |
| **Harness–environment co-evolution** | Task feedback improves both how each agent works (tools, skills, execution strategies) and what all agents share (data, memory, reusable capabilities). |
| **Experience-driven construction** | Successful projects, failures, and evaluation lessons become reusable experience, so AutoIA adapts to unfamiliar workloads instead of starting from scratch. |

## Results

Early internal evaluations show AutoIA matching or exceeding the best published results on more than ten benchmarks across data agents, agent memory, and RAG.

## Open challenges

- **Validation before sharing.** A wrong derived fact or a faulty tool can propagate across agents. Provenance, versioning, and task-level evaluation separate durable improvements from one-off wins.
- **From context to weights.** Training models with RL to manage and use context, so experience accumulates inside the model as well as around it.
