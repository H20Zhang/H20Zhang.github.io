---
layout: page
title: AutoIA @ ByteDance
description: A self-evolving context engine that builds the knowledge bases, memory, and retrieval tools agents need to work with private data—for agent memory, RAG, and data agents.
importance: 1
category: systems
project_group: bytedance
external_url: https://www.volcengine.com/product/context-search
external_label: Volcano Engine ContextSearch
related_publications: false
highlights:
  - label: Role
    value: Started & lead
  - label: Early Results
    value: 10+ benchmarks at or above best published results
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
        venue: Submitted 2026
        url: /publications/#Submitted-26-IGMem
        summary: Interaction-grounded memory for multimodal, multi-party conversations.
        role: Memory organized around the interactions it comes from.
  - area: Retrieval
    papers:
      - name: GATOR
        venue: Submitted 2026
        url: /publications/#Submitted-26-GATOR
        summary: Granularity-aware, token-optimized routing for efficient multimodal retrieval.
        role: Retrieving context at the right granularity for its token cost.
---

AutoIA is a system I started and lead at ByteDance. It automatically builds and improves the knowledge bases, memory, and retrieval tools that agents need to work with private data, learning from how agents perform on real tasks. AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on more than ten benchmarks across agent memory, RAG, and data agents.

## Why

Public knowledge is becoming part of every model; what sets an agent apart is the private data and experience it accumulates in its own setting. Turning that data into knowledge bases, memory, and skills is still largely hand-engineered for each workload, and what one agent learns rarely carries over to the next task or to other agents. AutoIA makes this construction something the system itself learns to do.

## Approach: IR-First

Database systems taught a durable lesson: explicit intermediate representations make complex systems easier to reason about, optimize, and control. AutoIA applies this lesson to agent context. Instead of evolving arbitrary generated code, it represents source data and derived context—summaries, entities, views, memory—in a composable **Context IR**, a shared, queryable representation. LLM agents explore and propose changes; the IR gives those changes a common foundation for validation, reuse, and optimization.

## How It Works

| Mechanism | What it does |
| --- | --- |
| **Context IR** | One queryable representation for source data (documents, tables, app records) and derived context. Schemas and ontologies evolve; memory is modeled as derived relations; indexes and caches serve as access paths. |
| **Agent-team construction** | Builder agents discover unfamiliar sources and construct context views, ingestion workflows, memory, tools, and skills, reusing prior solutions. |
| **Harness–environment co-evolution** | Task feedback improves both how each agent works—its harness of tools, skills, and strategies—and what all agents share: data, memory, and capabilities. |
| **Experience-driven construction** | Successful projects, failures, and evaluation lessons become reusable experience, so AutoIA adapts to new workloads instead of starting from scratch. |

Before an improvement is shared across agents, provenance, versioning, and task-level evaluation check that it is durable rather than a one-off win.

## Roadmap

1. **Evolve the tools.** AutoIA self-evolves context-management tools and architectures for agent memory, RAG, and data agents. *(Current; early results on more than ten benchmarks.)*
2. **Learn to use them.** Agent RL to train models that use AutoIA-evolved tools more effectively; these tools also serve as the training environment.
3. **Learn to manage context.** Agent RL to train models that manage both their immediate context and broader stores—knowledge bases, memory, and skills.
