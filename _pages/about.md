---
layout: about
title: About
seo_title: Hao Zhang — Research Scientist at ByteDance | Context & Memory for Long-Horizon Agents
permalink: /
subtitle: Research Scientist at ByteDance · Agent Context & Memory
chinese_name: 张颢
description: Hao Zhang researches context and memory for long-horizon agents—how knowledge is organized, retrieved, evolved through experience, and internalized into models—alongside AI-powered data systems, large-scale retrieval, and accelerator-native query engines.
keywords: Hao Zhang, ByteDance, long-horizon agents, agent context, agent memory, context management, context engineering, agentic retrieval, self-evolving agents, reinforcement learning for context management, Context IR, AI-powered data systems, vector search, graph databases, semantic query processing, hardware-accelerated data systems
last_modified_at: 2026-12-05
hero_title: Making Intelligence Cumulative.
hero_intro: |
  My current research focuses on **context and memory for long-horizon agents**—how knowledge is **organized**, **retrieved**, **evolved** through experience, and **internalized** into models.

  My background is in data systems, which shapes how I approach agent context. At Huawei, I architected [**GES**](/projects/3_ges/), a hundred-billion-edge graph database, and built its new query engine from scratch (**#1** on both [LDBC SNB Interactive](https://ldbcouncil.org/benchmarks/snb/interactive/) tracks).

  I received my **Ph.D. from The Chinese University of Hong Kong (CUHK)** in **2022**, advised by [**Prof. Jeffrey Xu Yu**](https://www.se.cuhk.edu.hk/people/academic-staff/prof-yu-xu-jeffrey/) and [**Prof. Hong Cheng**](https://www.se.cuhk.edu.hk/people/academic-staff/prof-cheng-hong/).

hero_connect: |
  **Connect & Internships** — Happy to discuss research and collaborations on **agent context & memory, RL for context management, and AI-powered data systems**. For **research internships at ByteDance (Shenzhen)**, email **zhanghaowuda12 [at] gmail [dot] com** with subject `[Intern]`.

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

<h3 class="about-item-title">AutoIA @ ByteDance — Context Engine for Long-Horizon Agents</h3>

I started and lead the research and architecture of **AutoIA**, an **IR-first context engine** that unifies structured data, documents, and agent memory into queryable context layers, and uses evaluation evidence and execution experience to co-evolve both context and agent harnesses. AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on **more than ten benchmarks** spanning data agents, agent memory, and RAG.

[Explore AutoIA →](/projects/1_autoia/)
</div>
</section>

<section class="about-section" aria-labelledby="research-directions">
<h2 class="about-section-label" id="research-directions">Research Directions</h2>
<div class="about-section-content">
<p class="about-research-lead">My research spans four directions that share one long-term goal: agents that can work, and keep improving, over long horizons.</p>
{% include research_directions.liquid %}
</div>
</section>

<section class="about-section" aria-labelledby="selected-systems">
<h2 class="about-section-label" id="selected-systems">Selected Systems</h2>
<div class="about-section-content" markdown="1">

<ul class="about-systems-list">
  <li>
    <h3 class="about-item-title"><a href="/projects/1_autoia/">AutoIA @ ByteDance</a> <span class="about-item-subtitle">— Context Engine for Long-Horizon Agents · Started &amp; lead</span></h3>
    <p>Organizes data, documents, and agent memory into <strong>queryable context layers</strong> that evolve with agent harnesses from experience. Drives self-evolution in Volcano Engine ContextSearch; early internal evaluations match or exceed the best published results on <strong>more than ten benchmarks</strong>.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/3_ges/">GES @ Huawei</a> <span class="about-item-subtitle">— Large-Scale Graph Database · Architecture &amp; query engine</span></h3>
    <p>A production graph database supporting <strong>hundreds of billions of edges</strong> and high-performance, real-time graph queries. Achieved audited <strong>#1 LDBC SNB Interactive results on both tracks</strong>.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/sema/">SEMA</a> <span class="about-item-subtitle">— LLM-Powered Databases · Project lead</span></h3>
    <p>Brings <strong>LLM reasoning into databases</strong>, enabling SQL to analyze structured data alongside natural-language content. Achieves <strong>2–10× speedups</strong> on evaluated semantic-query workloads.</p>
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
- **ByteDance Soaring Star Talent Program**（筋斗云人才计划）
- **Huawei TopMinds Talent Program (First Class · 天才少年最高档)** &amp; **Gold Individual Award (Top 1% · 个人金牌)**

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
