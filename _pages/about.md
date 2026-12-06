---
layout: about
title: About
seo_title: Hao Zhang — Research Scientist at ByteDance | Context & Memory for Long-Horizon Agents
permalink: /
subtitle: Research Scientist at ByteDance · Agent Context & Memory
chinese_name: 张颢
description: Hao Zhang researches context and memory for long-horizon agents—how private data and experience become knowledge bases, memory, and tools that agents use, and how models learn to use and manage them—alongside AI-powered data systems, large-scale retrieval, and GPU-accelerated query engines.
keywords: Hao Zhang, ByteDance, long-horizon agents, agent context, agent memory, context management, knowledge bases, retrieval, RAG, data agents, self-evolving agents, agent RL, reinforcement learning for tool use and context management, AI-powered data systems, vector search, graph databases, semantic query processing, GPU-accelerated query engines
last_modified_at: 2026-12-05
hero_title: Making Intelligence Cumulative.
hero_intro: |
  Public knowledge is becoming part of every model; what sets an agent apart is the private data and experience it gathers where it works—and those settings vary widely. My research focuses on **context and memory for long-horizon agents**: how an agent's context, knowledge, and memory should be represented and managed in each setting, how that design can evolve automatically, and how models can learn to use it.

  Previously at Huawei, I led several research and engineering teams and architected [**GES**](/projects/3_ges/), a hundred-billion-edge graph database, building its new query engine from scratch (**#1** on both [LDBC SNB Interactive](https://ldbcouncil.org/benchmarks/snb/interactive/) tracks).

  I received my Ph.D. from The Chinese University of Hong Kong (CUHK), advised by [Prof. Jeffrey Xu Yu](https://www.se.cuhk.edu.hk/people/academic-staff/prof-yu-xu-jeffrey/) and [Prof. Hong Cheng](https://www.se.cuhk.edu.hk/people/academic-staff/prof-cheng-hong/).

hero_connect: |
  **Connect & Internships** — Happy to discuss research and collaborations on agent memory and retrieval, RL for tool use and context management, and AI-powered data systems. Research interns at ByteDance (Shenzhen) work on these problems end to end, from building and evaluating systems to publishing at top venues. Email zhanghaowuda12 [at] gmail [dot] com with subject `[Intern]`.

profile:
  align: right
  image: homepage-cycling.jpeg
  image_alt: Hao Zhang cycling on the Tianfu Greenway
  image_circular: false

recent_publications: false
social: true

announcements:
  enabled: false
  scrollable: false
  limit: 5

latest_posts:
  enabled: false
  scrollable: true
  limit: 3
---

<section class="about-section" aria-labelledby="current-focus">
<h2 class="about-section-label" id="current-focus">Current Focus</h2>
<div class="about-section-content" markdown="1">

<h3 class="about-item-title">AutoIA @ ByteDance — Context Engine for Agents</h3>

I started and lead **AutoIA**, a system that automatically builds and improves what agents need to work with private data—knowledge bases, memory, and retrieval tools—by learning from how agents perform on real tasks. It drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search) (ByteDance's cloud context-search service). In early internal evaluations, it matches or exceeds the best published results on more than ten benchmarks in agent memory, RAG, and data agents.

Next, I am training models with reinforcement learning to make better use of the tools AutoIA builds, and to manage their own context.

[Explore AutoIA →](/projects/1_autoia/) · [Essay: Making Intelligence Cumulative →](/blog/2026/cumulative-intelligence-codec/)
</div>
</section>

<section class="about-section" aria-labelledby="research-directions">
<h2 class="about-section-label" id="research-directions">Research Directions</h2>
<div class="about-section-content">
<p class="about-research-lead">My research spans four directions that share one long-term goal: agents that get better the longer they work in a setting.</p>
{% include research_directions.liquid %}
</div>
</section>

<section class="about-section" aria-labelledby="selected-systems">
<h2 class="about-section-label" id="selected-systems">Selected Systems</h2>
<div class="about-section-content" markdown="1">

<p class="about-research-lead">Systems I designed or led, from agent context and memory to databases and query engines.</p>
<ul class="about-systems-list">
  <li>
    <h3 class="about-item-title"><a href="/projects/1_autoia/">AutoIA @ ByteDance</a> <span class="about-item-subtitle">— Context Engine for Agents · Started &amp; lead</span></h3>
    <p>Builds knowledge bases, memory, and retrieval tools for agents working with private data, then improves how it organizes and retrieves that context using feedback from real tasks.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/3_ges/">GES @ Huawei</a> <span class="about-item-subtitle">— Large-Scale Graph Database · Architecture &amp; query engine</span></h3>
    <p>A production graph database supporting hundreds of billions of edges and high-performance, real-time graph queries. Achieved audited <strong>#1 LDBC SNB Interactive results on both tracks</strong>.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/sema/">SEMA</a> <span class="about-item-subtitle">— LLM-Powered Databases · Project lead</span></h3>
    <p>Brings LLM reasoning into databases, enabling SQL to analyze structured data alongside natural-language content. Achieves <strong>2–10× speedups</strong> on evaluated semantic-query workloads.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/2_tqex/">TQEX @ Huawei</a> <span class="about-item-subtitle">— Hardware-Portable Database Acceleration · Led research line</span></h3>
    <p>Accelerates SQL analytics across NVIDIA and AMD GPUs and Apple chips through portable tensor execution. Achieves <strong>12.2× speedup over DuckDB and 22.7× over HeavyDB</strong> on supported TPC-H SF100 queries.</p>
  </li>
</ul>

[Explore All Systems →](/projects/)
</div>
</section>

<section class="about-section" aria-labelledby="highlights">
<h2 class="about-section-label" id="highlights">Highlights &amp; Honors</h2>
<div class="about-section-content" markdown="1">

- **35+ publications** across database systems and AI, including SIGMOD, PVLDB, ICDE, ATC, COLM, EMNLP, TKDE, and *The VLDB Journal*.
- **2× #1 World Records on [LDBC SNB Interactive](https://ldbcouncil.org/benchmarks/snb/interactive/)** — [**Declarative**, 2024](https://ldbcouncil.org/benchmarks/snb/interactive/2024-09-16-graph-engine-service-sf300/) (over **3,000×** the previous #2) and [**Imperative**, 2025](https://ldbcouncil.org/benchmarks/snb/interactive/2025-12-01-graph-engine-service-sf300/).
- **ByteDance Soaring Star Talent Program** <span class="about-zh" lang="zh-Hans">筋斗云人才计划</span>
- **Huawei TopMinds Talent Program (First Class)** <span class="about-zh" lang="zh-Hans">天才少年 · 最高档</span> and **Gold Individual Award (Top 1%)** <span class="about-zh" lang="zh-Hans">个人金牌</span>

[Full experience &amp; honors →](/experience/)
</div>
</section>

<section class="about-section" aria-labelledby="selected-publications">
<h2 class="about-section-label" id="selected-publications">Selected Publications</h2>
<div class="about-section-content">
{% include selected_publications.liquid %}
<p class="about-section-more"><a href="/publications/">All publications →</a></p>
</div>
</section>

<section class="about-section" aria-labelledby="recent-news">
<h2 class="about-section-label" id="recent-news">News</h2>
<div class="about-section-content">
{% include news.liquid limit=true %}
</div>
</section>
