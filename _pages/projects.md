---
layout: page
title: Systems
permalink: /projects/
description: These projects in retrieval, databases, and query processing support my research on agent harnesses, self-improving data systems, and long-horizon agents.
hide_description: true
nav: true
nav_order: 2
---
<div class="projects">
  <div class="systems-list">
    {% for group in site.data.systems_catalog %}
      <section class="systems-group" aria-labelledby="systems-{{ group.id }}">
        <h2 class="systems-group-label" id="systems-{{ group.id }}">{{ group.label }}</h2>
        <div class="systems-entries">
          {% for system in group.systems %}
            {% include systems_catalog_entry.liquid system=system %}
          {% endfor %}
        </div>
      </section>
    {% endfor %}
  </div>
</div>

[Browse papers by research area →](/publications/?view=area)
