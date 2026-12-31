---
layout: about
title: About
seo_title: Hao Zhang — RSI for Agent Harnesses and Data Systems | Context & Memory for Long-Horizon Agents
permalink: /
subtitle: Senior&nbsp;Research&nbsp;Scientist at&nbsp;ByteDance
chinese_name: 张颢
description: Hao Zhang is a Senior Research Scientist at ByteDance studying how AI agents improve agent harnesses and data systems through experiments and reuse knowledge across tasks.
keywords: Hao Zhang, ByteDance, recursive self-improvement, agent harnesses, RSI for data systems, autonomous experimentation, profiling, verification, long-horizon agents, agent context, agent memory, retrieval, AI-powered data systems, vector search, graph databases, semantic query processing, hardware-accelerated data systems
last_modified_at: 2026-12-18
hero_title: Chasing *recursive self-improvement.*
hero_intro: |
  I study how AI agents accumulate knowledge and improve their own capabilities over time. My current research interests span two complementary directions.

  In **recursive self-improvement for agent harnesses and data systems**, I build environments and tools that enable multi-agent teams to autonomously design, evaluate, and improve agent harnesses and data systems.

  In **context and memory for long-horizon agents**, I explore how agents accumulate and reuse knowledge across tasks and over time.

hero_background: |
  Previously at Huawei, I led several research and engineering teams and architected [**GES**](/projects/3_ges/), a graph database that achieved **#1 on both [LDBC SNB Interactive](https://ldbcouncil.org/benchmarks/snb/interactive/) tracks**.

  I received my Ph.D. from The Chinese University of Hong Kong (CUHK), advised by [Prof. Jeffrey Xu Yu](https://www.se.cuhk.edu.hk/people/academic-staff/prof-yu-xu-jeffrey/) and [Prof. Hong Cheng](https://www.se.cuhk.edu.hk/people/academic-staff/prof-cheng-hong/).

hero_connect: |
  **Connect & Internships** I welcome collaborations and am recruiting research interns at ByteDance in Shenzhen. Email zhanghaowuda12 [at] gmail [dot] com. For internships, include `[Intern]` in the subject line.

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

<h3 class="about-item-title">AutoIA @ ByteDance — Autonomous Research on Agent Harnesses</h3>

I started and now lead **AutoIA** (Automated Intelligence Architecture), a platform that enables AI agents to autonomously design, evaluate, and improve how they acquire and manage context, use and build tools, and develop reusable skills.

A distinctive feature of AutoIA is its **programmable data engine**, which allows agents to systematically redesign how information is represented, processed, and accessed. AutoIA also provides infrastructure for profiling, verification, and autonomous experimentation.

AutoIA drives self-evolution in [Volcano Engine ContextSearch](https://www.volcengine.com/product/context-search). In early internal evaluations, it matches or exceeds the best published results on more than ten benchmarks in agent memory, RAG, and data agents.

[Explore AutoIA →](/projects/1_autoia/) · [Essay: Making Intelligence Cumulative →](/blog/2026/cumulative-intelligence-codec/)
</div>
</section>

<section class="about-section" aria-labelledby="highlights">
<h2 class="about-section-label" id="highlights">Highlights &amp; Honors</h2>
<div class="about-section-content" markdown="1">

- **{% assign paper_count = 0 %}{% for area in site.data.research_areas %}{% assign paper_count = paper_count | plus: area.papers.size %}{% endfor %}{{ paper_count | divided_by: 10 | times: 10 }}+ research papers** in AI, Databases, and Systems, including work at ICLR, COLM, EMNLP, SIGMOD, VLDB, ICDE, and ATC.
- **2× World Records** on [LDBC SNB Interactive](https://ldbcouncil.org/benchmarks/snb/interactive/) — [Declarative, 2024](https://ldbcouncil.org/benchmarks/snb/interactive/2024-09-16-graph-engine-service-sf300/) and [Imperative, 2025](https://ldbcouncil.org/benchmarks/snb/interactive/2025-12-01-graph-engine-service-sf300/).
- ByteDance Soaring Star Talent Program <span class="about-zh" lang="zh-Hans">筋斗云人才计划</span>
- Huawei TopMinds Talent Program (First Class) <span class="about-zh" lang="zh-Hans">天才少年计划 · 最高档</span>
- Huawei Gold Award for Individual Excellence (Top 1%) <span class="about-zh" lang="zh-Hans">个人金牌</span>

[Full experience &amp; honors →](/experience/)
</div>
</section>

<section class="about-section" aria-labelledby="research-directions">
<h2 class="about-section-label" id="research-directions">Research Areas</h2>
<div class="about-section-content">
{% include research_directions.liquid %}
</div>
</section>

<section class="about-section" aria-labelledby="selected-systems">
<h2 class="about-section-label" id="selected-systems">Selected Systems</h2>
<div class="about-section-content" markdown="1">

<ul class="about-systems-list">
  <li>
    <h3 class="about-item-title"><a href="/projects/1_autoia/">AutoIA @ ByteDance</a> <span class="about-item-subtitle">Self-Evolving Agent Harnesses</span></h3>
    <p>I founded and lead AutoIA. Teams of agents propose changes to memory, tools, or skills, run controlled experiments, and use the results to decide what to try next.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/3_ges/">GES @ Huawei</a> <span class="about-item-subtitle">Large-Scale Graph Database</span></h3>
    <p>I designed the architecture of GES and built its factorized query engine from scratch. GES supports graphs with hundreds of billions of edges and earned audited <strong>#1 rankings on both LDBC SNB Interactive tracks</strong> (Declarative in 2024 and Imperative in 2025).</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/sema/">SEMA</a> <span class="about-item-subtitle">LLM-Powered Semantic Query Engine</span></h3>
    <p>I co-led SEMA and designed its architecture for querying structured data and natural-language text together in SQL. SEMA achieved <strong>2–10× speedups</strong> over three baselines across 26 semantic queries.</p>
  </li>
  <li>
    <h3 class="about-item-title"><a href="/projects/2_tqex/">TQEX @ Huawei</a> <span class="about-item-subtitle">Hardware-Portable Query Processing</span></h3>
    <p>I led the research behind TQEX, which runs SQL analytics on NVIDIA GPUs, AMD GPUs, and Apple silicon using tensor operations. On supported TPC-H SF100 queries, TQEX achieved a <strong>12.2× speedup over DuckDB and 22.7× over HeavyDB</strong>.</p>
  </li>
</ul>

[Explore All Systems →](/projects/)
</div>
</section>

<section class="about-section about-publications" aria-labelledby="selected-publications">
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
