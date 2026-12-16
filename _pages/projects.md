---
layout: page
title: Systems
permalink: /projects/
description: My work on recursive self-improvement for data systems and context and memory for long-horizon agents builds on these projects in retrieval, databases, and query processing.
hide_description: true
nav: true
nav_order: 2
---
In [AutoIA](/projects/1_autoia/), agents run experiments to improve the memory and retrieval tools they use. The systems below span that work and my research on search, query engines, and distributed analytics.

[Papers by research area →](/publications/)

<div class="projects">
  <div class="systems-list">
    {% for group in site.data.systems_catalog %}
      <section class="systems-group" aria-labelledby="systems-{{ group.id }}">
        <h2 class="systems-group-label" id="systems-{{ group.id }}">{{ group.label }}</h2>
        <div class="systems-grid">
          {% for system in group.systems %}
            {% include systems_catalog_entry.liquid system=system %}
          {% endfor %}
        </div>
      </section>
    {% endfor %}
  </div>
</div>
