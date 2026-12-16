---
layout: about
title: About
seo_title: Hao Zhang — RSI for Data Systems | Context & Memory for Long-Horizon Agents
permalink: /
subtitle: Research Scientist at ByteDance · RSI for Data Systems · Agent Context & Memory
chinese_name: 张颢
description: Hao Zhang is a Research Scientist at ByteDance studying recursive self-improvement for data systems and context and memory for long-horizon agents.
keywords: Hao Zhang, ByteDance, recursive self-improvement, RSI for data systems, long-horizon agents, agent context, agent memory, context management, knowledge bases, retrieval, RAG, data agents, self-evolving agents, agent RL, reinforcement learning for tool use and context management, AI-powered data systems, vector search, graph databases, semantic query processing, GPU-accelerated query engines
last_modified_at: 2026-12-16
hero_title: Making Intelligence Cumulative.
hero_intro: |
  I study how AI agents discover new knowledge and build on past experience to improve their capabilities over time.

  My research focuses on two complementary directions: **recursive self-improvement for data systems**, where I develop methods and infrastructure for autonomous experimentation, evaluation, and system optimization; and **context and memory for long-horizon agents**, where I study how agents organize, accumulate, and reuse knowledge and experience.

  Previously at Huawei, I led several research and engineering teams and architected [**GES**](/projects/3_ges/), a hundred-billion-edge graph database, building its new query engine from scratch (**#1** on both [LDBC SNB Interactive](https://ldbcouncil.org/benchmarks/snb/interactive/) tracks).

  I received my Ph.D. from The Chinese University of Hong Kong (CUHK), advised by [Prof. Jeffrey Xu Yu](https://www.se.cuhk.edu.hk/people/academic-staff/prof-yu-xu-jeffrey/) and [Prof. Hong Cheng](https://www.se.cuhk.edu.hk/people/academic-staff/prof-cheng-hong/).

hero_connect: |
  **Connect & Internships** — Happy to discuss research and collaborations on RSI for data systems, agent context and memory, RL for tool use and context management, and AI-powered data systems. Research interns at ByteDance (Shenzhen) work on these problems end to end, from building and evaluating systems to publishing at top venues. Email zhanghaowuda12 [at] gmail [dot] com with subject `[Intern]`.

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

<h3 class="about-item-title">AutoIA @ ByteDance — Autonomous Research for Agent Context Systems</h3>

I started and lead **AutoIA**, a system that enables AI agents to autonomously design, evaluate, and improve the context systems they rely on, including knowledge bases, memory, and retrieval tools.

AutoIA combines a programmable data engine with infrastructure for profiling, verification, and autonomous experimentation. Agents analyze execution traces, identify failure modes, propose and test new designs, and accumulate research experience across iterations.

AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on more than ten benchmarks in agent memory, RAG, and data agents.

[Explore AutoIA →](/projects/1_autoia/) · [Essay: Making Intelligence Cumulative →](/blog/2026/cumulative-intelligence-codec/)
</div>
</section>

<section class="about-section" aria-labelledby="research-directions">
<h2 class="about-section-label" id="research-directions">Research Directions</h2>
<div class="about-section-content">
<p class="about-research-lead">Across these six directions, I study how agents improve data systems, how they use memory, and how to make both efficient at scale.</p>
{% include research_directions.liquid %}
</div>
</section>

<section class="about-section" aria-labelledby="selected-systems">
<h2 class="about-section-label" id="selected-systems">Selected Systems</h2>
<div class="about-section-content" markdown="1">

<p class="about-research-lead">Systems I designed or led, from agent context and memory to databases and query engines.</p>
<ul class="about-systems-list">
  <li>
    <h3 class="about-item-title"><a href="/projects/1_autoia/">AutoIA @ ByteDance</a> <span class="about-item-subtitle">— Autonomous Research · Started &amp; lead</span></h3>
    <p>Agents use AutoIA to diagnose failures, test changes to memory and retrieval, and reuse the results in later experiments.</p>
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
