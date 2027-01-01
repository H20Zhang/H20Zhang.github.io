---
layout: about
title: About
seo_title: Hao Zhang — Recursive Self-Improvement in Multi-Agent AI Systems
permalink: /
subtitle: Senior&nbsp;Research&nbsp;Scientist at&nbsp;ByteDance
chinese_name: 张颢
description: Hao Zhang studies recursive self-improvement in multi-agent AI systems at ByteDance, focusing on autonomous research, agent memory, and reinforcement learning.
keywords: Hao Zhang, ByteDance, recursive self-improvement, multi-agent AI systems, agent harnesses, autonomous research, reinforcement learning, scalable environments, profiling, verification, long-horizon agents, agent context, agent memory, retrieval, AI-powered data systems, vector search, graph databases, semantic query processing, hardware-accelerated data systems
last_modified_at: 2026-12-31
hero_title: Chasing *recursive self-improvement.*
hero_intro: |
  I study recursive self-improvement in multi-agent AI systems. My research spans three complementary directions.

  - **Autonomous Research for Agent Harnesses and Data Systems**
  - **Context and Memory for Long-Horizon Agents**
  - **Agent Learning in Scalable Environments**

hero_background: |
  Previously at Huawei, I led multiple teams in data infrastructure research and engineering.

  I received my Ph.D. from The Chinese University of Hong Kong (CUHK), advised by [Prof. Jeffrey Xu Yu](https://www.se.cuhk.edu.hk/people/academic-staff/prof-yu-xu-jeffrey/) and [Prof. Hong Cheng](https://www.se.cuhk.edu.hk/people/academic-staff/prof-cheng-hong/).

hero_connect: |
  **Connect & Internships**

  I welcome collaborations and am recruiting research interns at ByteDance in Shenzhen. Email zhanghaowuda12 [at] gmail [dot] com. For internships, include `[Intern]` in the subject line.

# Each homepage area may point to zero or more publication topics.
research_groups:
  - topics: [data-systems-rsi]
  - topics: [agentic-systems]
  - title: Agent Learning in Scalable Environments
    question: How do the scale and diversity of training environments affect an agent’s ability to generalize to unseen tasks?
  - topics: [ai-data-systems]
  - topics: [scalable-retrieval]
  - title: Distributed & Hardware-Accelerated Data Systems
    question: How can we efficiently execute SQL and graph workloads across distributed machines and heterogeneous accelerators?
    topics: [scalable-systems, hardware-acceleration]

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

<h3 class="about-item-title">AutoIA @ ByteDance — A Platform for Autonomous Research</h3>

I founded and lead **AutoIA** (Automated Intelligence Architecture Platform) at ByteDance. Our goal is to enable teams of AI agents to autonomously research and improve the very systems that underpin their own intelligence.

At its core is an **extensible semantic data infrastructure** that enables agents to systematically explore alternative designs for context management, memory, tools, and skills.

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
    <h3 class="about-item-title"><a href="/projects/1_autoia/">AutoIA @ ByteDance</a> <span class="about-item-subtitle">Autonomous Research Platform</span></h3>
    <p>I founded and lead AutoIA, which enables teams of AI agents to improve their own harnesses. <strong>Volcano Engine ContextSearch</strong> uses AutoIA to test and refine retrieval strategies through controlled experiments.</p>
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
