---
layout: page
title: Systems
permalink: /projects/
description: These projects in retrieval, databases, and query processing support my research on agent harnesses, self-improving data systems, and long-horizon agents.
hide_description: true
nav: true
nav_order: 2
---
In [AutoIA](/projects/1_autoia/), agents run experiments to improve how they manage context, build tools, and develop reusable skills.

[Papers by research area →](/publications/?view=area)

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
