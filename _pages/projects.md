---
layout: page
title: Systems
permalink: /projects/
description: Systems I have started, led, or contributed to—from context engines for long-horizon agents to the data and retrieval systems they build on.
nav: true
nav_order: 2
---

Systems I have started, led, or contributed to—from **context engines for long-horizon agents** to the data and retrieval systems they build on.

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
